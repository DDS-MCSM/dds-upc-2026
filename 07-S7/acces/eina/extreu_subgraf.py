#!/usr/bin/env python3
"""Extreu un subgraf de KGCS a partir d'una llista de CVE i l'escriu com a script Cypher autònom.

El tall segueix, des de cada CVE llavor, aquests camins (i només les relacions que hi són):

  1. Un salt des del CVE per CAUSED_BY, HAS_SCORE, HAS_EPSS, HAS_KEV_ENTRY, HAS_SSVC,
     REFERENCES, AFFECTS i HAS_CONFIGURATION.
  2. L'arbre de configuració sencer (també on els criteris no arriben a cap Platform):
     HAS_CONFIGURATION -> HAS_NODE -> MATCHES_CRITERIA, i d'aquí MATCHES_PLATFORM -> Platform
     (4 salts fins a la plataforma).
  3. Plataformes pel camí curt: AFFECTS -> PlatformConfiguration -> MATCHES_PLATFORM -> Platform.
  4. La cadena d'atac: CAUSED_BY -> Weakness -> DEMONSTRATED_BY -> AttackPattern
     -> IMPLEMENTS -> Technique -> MITIGATED_BY -> DefensiveTechnique (i cada prefix).

A més hi afegeix el node BuildMetadata, que diu de quin build surt el subgraf. No s'hi afegeix
cap relació que no sigui en aquests camins: el subgraf no inventa dreceres.

Només llegeix (sessió READ). No cal APOC. La sortida té un ordre fix (etiquetes en un ordre
establert, files per clau, propietats per nom), de manera que dues execucions sobre la mateixa
base donen els mateixos bytes.

Ús:
  python extreu_subgraf.py --database kgcs-2026-11-27 \\
      --seeds CVE-2021-44228,CVE-2017-5645 --out subgraf-cas.cypher
  python extreu_subgraf.py --database neo4j --seeds-file llavors.txt --out mostra.cypher

Connexió: --uri (per defecte bolt://127.0.0.1:7687), --user (neo4j) i la contrasenya amb
--password-file o la variable d'entorn NEO4J_PASSWORD. Si no hi ha cap de les dues, la demana.

El fitxer resultant es carrega en una base buida amb `cypher-shell -f` o enganxant-lo al
Neo4j Browser.
"""

from __future__ import annotations

import argparse
import getpass
import json
import os
import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field

# ---------------------------------------------------------------------------
# Esquema: etiqueta -> clau única. L'ordre d'aquesta taula és l'ordre de sortida.
# ---------------------------------------------------------------------------
KEYS: dict[str, str] = {
    "Vulnerability": "cveId",
    "Reference": "referenceUrl",
    "VulnerabilityConfiguration": "vcId",
    "VulnerabilityConfigurationNode": "vcnId",
    "Score": "scoreId",
    "KevEntry": "cveId",
    "EpssScore": "epssId",
    "SsvcDecision": "ssvcId",
    "Weakness": "cweId",
    "PlatformConfiguration": "matchCriteriaId",
    "Platform": "cpeNameId",
    "AttackPattern": "capecId",
    "Technique": "attackId",
    "DefensiveTechnique": "d3fendId",
}
META_LABEL = "BuildMetadata"
EXTRA_CONSTRAINTS = [("Platform", "cpeUri")]
RANGE_INDEXES = [("Vulnerability", "published"), ("Score", "version")]
BATCH = 500

ONE_HOP = "CAUSED_BY|HAS_SCORE|HAS_EPSS|HAS_KEV_ENTRY|HAS_SSVC|REFERENCES|AFFECTS|HAS_CONFIGURATION"
CUT_QUERY = f"""
MATCH (v:Vulnerability) WHERE v.cveId IN $seeds
CALL (v) {{
  MATCH p=(v)-[:{ONE_HOP}]->() RETURN p
  UNION
  MATCH p=(v)-[:HAS_CONFIGURATION]->(:VulnerabilityConfiguration)-[:HAS_NODE]->(:VulnerabilityConfigurationNode)
         -[:MATCHES_CRITERIA]->(:PlatformConfiguration)-[:MATCHES_PLATFORM]->(:Platform) RETURN p
  UNION
  MATCH p=(v)-[:HAS_CONFIGURATION]->(:VulnerabilityConfiguration)-[:HAS_NODE]->(:VulnerabilityConfigurationNode) RETURN p
  UNION
  MATCH p=(v)-[:HAS_CONFIGURATION]->(:VulnerabilityConfiguration)-[:HAS_NODE]->(:VulnerabilityConfigurationNode)
         -[:MATCHES_CRITERIA]->(:PlatformConfiguration) RETURN p
  UNION
  MATCH p=(v)-[:AFFECTS]->(:PlatformConfiguration)-[:MATCHES_PLATFORM]->(:Platform) RETURN p
  UNION
  MATCH p=(v)-[:CAUSED_BY]->(:Weakness)-[:DEMONSTRATED_BY]->(:AttackPattern) RETURN p
  UNION
  MATCH p=(v)-[:CAUSED_BY]->(:Weakness)-[:DEMONSTRATED_BY]->(:AttackPattern)-[:IMPLEMENTS]->(:Technique) RETURN p
  UNION
  MATCH p=(v)-[:CAUSED_BY]->(:Weakness)-[:DEMONSTRATED_BY]->(:AttackPattern)-[:IMPLEMENTS]->(:Technique)
         -[:MITIGATED_BY]->(:DefensiveTechnique) RETURN p
}}
WITH collect(p) AS ps
CALL (ps) {{ UNWIND ps AS p UNWIND nodes(p) AS n RETURN collect(DISTINCT n) AS ns }}
CALL (ps) {{ UNWIND ps AS p UNWIND relationships(p) AS r RETURN collect(DISTINCT r) AS rs }}
RETURN ns, rs
"""
SEEDS_QUERY = "MATCH (v:Vulnerability) WHERE v.cveId IN $seeds RETURN v.cveId AS id"
META_QUERY = f"MATCH (b:`{META_LABEL}`) RETURN b"


# ---------------------------------------------------------------------------
# Model
# ---------------------------------------------------------------------------
TEMPORAL_FNS = ("datetime", "localdatetime", "date", "time", "localtime", "duration")


@dataclass(frozen=True)
class Temporal:
    """Valor temporal de Cypher: es serialitza com a fn("iso")."""

    fn: str
    iso: str


@dataclass
class Node:
    labels: tuple[str, ...]
    props: dict


@dataclass
class Rel:
    type: str
    start: tuple[str, object]  # (etiqueta principal, valor de la clau)
    end: tuple[str, object]
    props: dict


@dataclass
class Subgraph:
    nodes: list[Node] = field(default_factory=list)
    rels: list[Rel] = field(default_factory=list)


def primary_label(labels) -> str:
    for lab in KEYS:
        if lab in labels:
            return lab
    if META_LABEL in labels:
        return META_LABEL
    raise ValueError(f"etiqueta sense clau coneguda: {sorted(labels)} (afegeix-la a KEYS)")


def node_ref(n: Node) -> tuple[str, object]:
    lab = primary_label(n.labels)
    return lab, n.props[KEYS[lab]]


# ---------------------------------------------------------------------------
# Serialització
# ---------------------------------------------------------------------------
def ident(name: str) -> str:
    return "`" + name.replace("`", "``") + "`"


def lit(v) -> str:
    if isinstance(v, Temporal):
        return f"{v.fn}({json.dumps(v.iso)})"
    if isinstance(v, bool) or v is None or isinstance(v, (int, str)):
        return json.dumps(v, ensure_ascii=False)
    if isinstance(v, float):
        if v != v or v in (float("inf"), float("-inf")):
            raise ValueError(f"valor float no representable: {v}")
        return json.dumps(v)
    if isinstance(v, (list, tuple)):
        return "[" + ",".join(lit(x) for x in v) + "]"
    raise TypeError(f"tipus de propietat no suportat: {type(v).__name__} ({v!r})")


def maplit(m: dict) -> str:
    return "{" + ",".join(f"{ident(k)}:{lit(m[k])}" for k in sorted(m)) + "}"


def _sort_key(v) -> str:
    return str(v)


def summary(g: Subgraph) -> tuple[Counter, Counter]:
    return (Counter(primary_label(n.labels) for n in g.nodes), Counter(r.type for r in g.rels))


def serialise(g: Subgraph, seeds: list[str], title: str) -> str:
    """Script Cypher autònom amb ordre fix. Valida claus úniques i extrems de relació."""
    by_label: dict[tuple[str, ...], list[dict]] = defaultdict(list)
    seen: set[tuple[str, object]] = set()
    meta = []
    for n in g.nodes:
        lab = primary_label(n.labels)
        if lab == META_LABEL:
            meta.append(n)
            continue
        ref = node_ref(n)
        if ref in seen:
            raise ValueError(f"clau repetida: {ref}")
        seen.add(ref)
        by_label[tuple(sorted(n.labels, key=lambda x: (x != lab, x)))].append(n.props)
    if len(meta) != 1:
        raise ValueError(f"cal exactament un node {META_LABEL}; n'hi ha {len(meta)}")
    for r in g.rels:
        for end in (r.start, r.end):
            if end not in seen:
                raise ValueError(f"relació {r.type} amb un extrem que no és al subgraf: {end}")

    mp = meta[0].props
    nl, rl = summary(g)
    present = [lab for lab in KEYS if nl.get(lab)]
    out = [
        f"// {title}",
        f"// Llavors ({len(seeds)}): {', '.join(seeds)}",
        f"// Font: {META_LABEL} specVersion {mp.get('specVersion')} · buildTimestamp "
        f"{_plain(mp.get('buildTimestamp'))} · pipelineCommit {mp.get('pipelineCommit')}",
        f"// Contingut: {len(g.nodes)} nodes, {len(g.rels)} relacions",
        "// Nodes: " + ", ".join(f"{lab} {nl[lab]}" for lab in present + [META_LABEL] if nl.get(lab)),
        "// Relacions: " + ", ".join(f"{t} {rl[t]}" for t in sorted(rl)),
        "// Generat amb extreu_subgraf.py. Per a cypher-shell -f o el Neo4j Browser, en una base buida; no cal APOC.",
    ]
    for lab in present:
        k = KEYS[lab]
        out.append(f"CREATE CONSTRAINT {ident(lab + '_' + k)} IF NOT EXISTS FOR (n:{ident(lab)}) REQUIRE n.{ident(k)} IS UNIQUE;")
    for lab, k in EXTRA_CONSTRAINTS:
        if lab in present:
            out.append(f"CREATE CONSTRAINT {ident(lab + '_' + k)} IF NOT EXISTS FOR (n:{ident(lab)}) REQUIRE n.{ident(k)} IS UNIQUE;")
    for lab, k in RANGE_INDEXES:
        if lab in present:
            out.append(f"CREATE RANGE INDEX {ident(lab + '_' + k)} IF NOT EXISTS FOR (n:{ident(lab)}) ON (n.{ident(k)});")
    out.append("CALL db.awaitIndexes(300);")

    order = {lab: i for i, lab in enumerate(KEYS)}
    for labels in sorted(by_label, key=lambda ls: (order[ls[0]], ls)):
        k = KEYS[labels[0]]
        rows = sorted(by_label[labels], key=lambda p: _sort_key(p[k]))
        lbl = "".join(":" + ident(x) for x in labels)
        for j in range(0, len(rows), BATCH):
            chunk = rows[j:j + BATCH]
            out.append(f"UNWIND [{','.join(maplit(p) for p in chunk)}] AS p CREATE (n{lbl}) SET n = p;")
    mlabels = "".join(":" + ident(x) for x in sorted(meta[0].labels, key=lambda x: (x != META_LABEL, x)))
    out.append(f"CREATE ({mlabels} {maplit(mp)});")

    grp: dict[tuple[str, str, str], list[Rel]] = defaultdict(list)
    for r in g.rels:
        grp[(r.type, r.start[0], r.end[0])].append(r)
    for (t, sl, el) in sorted(grp):
        rows = sorted(grp[(t, sl, el)], key=lambda r: (_sort_key(r.start[1]), _sort_key(r.end[1]), maplit(r.props)))
        for j in range(0, len(rows), BATCH):
            chunk = rows[j:j + BATCH]
            lst = ",".join(f"{{s:{lit(r.start[1])},e:{lit(r.end[1])},p:{maplit(r.props)}}}" for r in chunk)
            out.append(
                f"UNWIND [{lst}] AS r MATCH (a:{ident(sl)} {{{ident(KEYS[sl])}:r.s}}) "
                f"MATCH (b:{ident(el)} {{{ident(KEYS[el])}:r.e}}) CREATE (a)-[x:{ident(t)}]->(b) SET x += r.p;"
            )
    return "\n".join(out) + "\n"


def _plain(v) -> str:
    return v.iso if isinstance(v, Temporal) else str(v)


# ---------------------------------------------------------------------------
# Lectura d'un script generat (per a proves, el control i l'explorer)
# ---------------------------------------------------------------------------
class _P:
    def __init__(self, s: str, i: int = 0):
        self.s, self.i = s, i

    def ws(self):
        while self.i < len(self.s) and self.s[self.i] in " \t":
            self.i += 1

    def eat(self, tok: str):
        self.ws()
        if not self.s.startswith(tok, self.i):
            raise ValueError(f"s'esperava {tok!r} a la posició {self.i}: {self.s[self.i:self.i + 40]!r}")
        self.i += len(tok)

    def peek(self) -> str:
        self.ws()
        return self.s[self.i] if self.i < len(self.s) else ""

    def string(self) -> str:
        j = self.i + 1
        while True:
            c = self.s[j]
            if c == "\\":
                j += 2
                continue
            if c == '"':
                break
            j += 1
        tok = self.s[self.i:j + 1]
        self.i = j + 1
        return json.loads(tok)

    def key(self) -> str:
        self.ws()
        if self.s[self.i] == "`":
            j = self.i + 1
            buf = []
            while True:
                if self.s[j] == "`":
                    if self.s.startswith("``", j):
                        buf.append("`")
                        j += 2
                        continue
                    break
                buf.append(self.s[j])
                j += 1
            self.i = j + 1
            return "".join(buf)
        m = re.compile(r"[A-Za-z_][A-Za-z0-9_]*").match(self.s, self.i)
        self.i = m.end()
        return m.group(0)

    def value(self):
        c = self.peek()
        if c == "{":
            self.eat("{")
            m = {}
            if self.peek() == "}":
                self.eat("}")
                return m
            while True:
                k = self.key()
                self.eat(":")
                m[k] = self.value()
                if self.peek() == ",":
                    self.eat(",")
                    continue
                self.eat("}")
                return m
        if c == "[":
            self.eat("[")
            xs = []
            if self.peek() == "]":
                self.eat("]")
                return xs
            while True:
                xs.append(self.value())
                if self.peek() == ",":
                    self.eat(",")
                    continue
                self.eat("]")
                return xs
        if c == '"':
            return self.string()
        for fn in TEMPORAL_FNS:
            if self.s.startswith(fn + "(", self.i):
                self.i += len(fn) + 1
                iso = self.string()
                self.eat(")")
                return Temporal(fn, iso)
        for word, val in (("true", True), ("false", False), ("null", None)):
            if self.s.startswith(word, self.i):
                self.i += len(word)
                return val
        m = re.compile(r"-?\d+(\.\d+)?([eE][-+]?\d+)?").match(self.s, self.i)
        if not m:
            raise ValueError(f"valor no reconegut a {self.i}: {self.s[self.i:self.i + 40]!r}")
        self.i = m.end()
        return float(m.group(0)) if (m.group(1) or m.group(2)) else int(m.group(0))


_RE_NODES = re.compile(r"^UNWIND (\[.*\]) AS p CREATE \(n((?::`(?:[^`]|``)+`)+)\) SET n = p;$")
_RE_META = re.compile(r"^CREATE \(((?::`(?:[^`]|``)+`)+) (\{.*\})\);$")
_RE_RELS = re.compile(
    r"^UNWIND (\[.*\]) AS r MATCH \(a:`((?:[^`]|``)+)` \{`(?:[^`]|``)+`:r\.s\}\) "
    r"MATCH \(b:`((?:[^`]|``)+)` \{`(?:[^`]|``)+`:r\.e\}\) CREATE \(a\)-\[x:`((?:[^`]|``)+)`\]->\(b\) SET x \+= r\.p;$"
)
_RE_LABELS = re.compile(r":`((?:[^`]|``)+)`")


def _labels(s: str) -> tuple[str, ...]:
    return tuple(x.replace("``", "`") for x in _RE_LABELS.findall(s))


def parse(text: str) -> tuple[Subgraph, list[str]]:
    """Torna el subgraf i les sentències d'esquema (restriccions, índexs, CALL) d'un script."""
    g, schema = Subgraph(), []
    for line in text.splitlines():
        if not line or line.startswith("//"):
            continue
        if line.startswith(("CREATE CONSTRAINT", "CREATE RANGE INDEX", "CALL ")):
            schema.append(line)
            continue
        m = _RE_NODES.match(line)
        if m:
            labels = _labels(m.group(2))
            for p in _P(m.group(1)).value():
                g.nodes.append(Node(labels, p))
            continue
        m = _RE_META.match(line)
        if m:
            g.nodes.append(Node(_labels(m.group(1)), _P(m.group(2)).value()))
            continue
        m = _RE_RELS.match(line)
        if m:
            sl, el, t = (x.replace("``", "`") for x in m.group(2, 3, 4))
            for r in _P(m.group(1)).value():
                g.rels.append(Rel(t, (sl, r["s"]), (el, r["e"]), r["p"]))
            continue
        raise ValueError(f"línia no reconeguda: {line[:80]!r}")
    return g, schema


# ---------------------------------------------------------------------------
# Lectura del graf
# ---------------------------------------------------------------------------
def convert(v):
    """Valor del driver -> valor serialitzable (Temporal per a dates i hores)."""
    from neo4j import time as nt

    if isinstance(v, (list, tuple)):
        return [convert(x) for x in v]
    if isinstance(v, nt.DateTime):
        iso = _trim(v.iso_format())
        if v.tzinfo is None:
            return Temporal("localdatetime", iso)
        zone = getattr(v.tzinfo, "zone", None)
        if v.utcoffset().total_seconds() == 0 and zone in (None, "UTC"):
            return Temporal("datetime", re.sub(r"\+00:00$", "Z", iso))
        return Temporal("datetime", iso + (f"[{zone}]" if zone else ""))
    if isinstance(v, nt.Date):
        return Temporal("date", v.iso_format())
    if isinstance(v, nt.Time):
        return Temporal("time" if v.tzinfo else "localtime", _trim(v.iso_format()))
    if isinstance(v, nt.Duration):
        return Temporal("duration", v.iso_format())
    if isinstance(v, (bool, int, float, str)):
        return v
    raise TypeError(f"tipus de propietat no suportat: {type(v).__name__}")


def _trim(iso: str) -> str:
    # 23:59:09.000000000+00:00 -> 23:59:09+00:00 ; .120000000 -> .12
    return re.sub(r"\.(\d*?)0+(?=$|[-+Z\[])", lambda m: ("." + m.group(1)) if m.group(1) else "", iso)


def extract(driver, database: str, seeds: list[str]) -> Subgraph:
    import neo4j

    with driver.session(database=database, default_access_mode=neo4j.READ_ACCESS) as s:
        found = {r["id"] for r in s.run(SEEDS_QUERY, seeds=seeds)}
        missing = [x for x in seeds if x not in found]
        if missing:
            raise SystemExit(f"CVE que no són a la base {database}: {', '.join(missing)}")
        rec = s.run(CUT_QUERY, seeds=seeds).single()
        metas = [r["b"] for r in s.run(META_QUERY)]
    if len(metas) != 1:
        raise SystemExit(f"la base {database} té {len(metas)} nodes {META_LABEL}; se n'espera 1")

    g = Subgraph()
    ref: dict[str, tuple[str, object]] = {}
    for n in list(rec["ns"]) + metas:
        node = Node(tuple(sorted(n.labels)), {k: convert(v) for k, v in n.items()})
        g.nodes.append(node)
        if primary_label(node.labels) != META_LABEL:
            ref[n.element_id] = node_ref(node)
    for r in rec["rs"]:
        g.rels.append(Rel(r.type, ref[r.start_node.element_id], ref[r.end_node.element_id],
                          {k: convert(v) for k, v in r.items()}))
    return g


def read_seeds(arg: str | None, path: str | None) -> list[str]:
    seeds: list[str] = []
    if arg:
        seeds += [x.strip() for x in arg.split(",") if x.strip()]
    if path:
        with open(path, encoding="utf-8") as f:
            for line in f:
                line = line.split("#", 1)[0].strip()
                if line:
                    seeds.append(line)
    seen, out = set(), []
    for x in seeds:
        if not re.fullmatch(r"CVE-\d{4}-\d{4,}", x):
            raise SystemExit(f"identificador de CVE no vàlid: {x!r}")
        if x not in seen:
            seen.add(x)
            out.append(x)
    if not out:
        raise SystemExit("cal almenys un CVE (--seeds o --seeds-file)")
    return sorted(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--database", required=True)
    ap.add_argument("--seeds", help="CVE separats per comes")
    ap.add_argument("--seeds-file", help="un CVE per línia; # per a comentaris")
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="Subgraf de KGCS")
    ap.add_argument("--uri", default="bolt://127.0.0.1:7687")
    ap.add_argument("--user", default="neo4j")
    ap.add_argument("--password-file")
    a = ap.parse_args(argv)

    seeds = read_seeds(a.seeds, a.seeds_file)
    if a.password_file:
        with open(a.password_file, encoding="utf-8") as f:
            pw = f.read().strip()
    else:
        pw = os.environ.get("NEO4J_PASSWORD") or getpass.getpass("Contrasenya de Neo4j: ")

    import neo4j

    with neo4j.GraphDatabase.driver(a.uri, auth=(a.user, pw)) as drv:
        g = extract(drv, a.database, seeds)
    text = serialise(g, seeds, a.title)
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    nl, rl = summary(g)
    print(f"{a.out}: {len(g.nodes)} nodes, {len(g.rels)} relacions, {len(text.encode('utf-8'))} bytes")
    print("nodes:", dict(sorted(nl.items())))
    print("relacions:", dict(sorted(rl.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
