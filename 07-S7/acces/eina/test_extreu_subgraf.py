"""Proves de la serialització d'extreu_subgraf.py. No necessiten Neo4j.

    python -m unittest test_extreu_subgraf.py -v
"""

import random
import re
import unittest

import extreu_subgraf as X
from extreu_subgraf import Node, Rel, Subgraph, Temporal


def petit() -> Subgraph:
    g = Subgraph()
    g.nodes = [
        Node(("Vulnerability",), {"cveId": "CVE-2021-44228", "published": "2021-12-10T10:15:09.143", "source": "a"}),
        Node(("Vulnerability",), {"cveId": "CVE-2017-5645", "published": "2017-04-17T21:59:00.373"}),
        Node(("Weakness",), {"cweId": "CWE-917", "name": "Expression Language Injection ('EL \"x\"')",
                             "mappingReasons": ["Acceptable-Use"], "description": "línia 1\nlínia 2\t\\ fi"}),
        Node(("Weakness",), {"cweId": "CWE-20", "name": "Improper Input Validation"}),
        Node(("Score",), {"scoreId": "CVE-2021-44228_3.1", "baseScore": 10.0, "version": "3.1", "n": 3}),
        Node(("EpssScore",), {"epssId": "e1", "score": 1e-05, "percentile": 0.99787}),
        Node(("BuildMetadata",), {"specVersion": "1.2.1", "pipelineCommit": "683f42b",
                                  "buildTimestamp": Temporal("datetime", "2026-11-27T08:50:27Z"),
                                  "sourceSnapshots": ["CWE=5.0", "KEV=2026.11.25"]}),
    ]
    g.rels = [
        Rel("CAUSED_BY", ("Vulnerability", "CVE-2021-44228"), ("Weakness", "CWE-917"),
            {"types": ["Primary"], "sources": ["nvd@nist.gov"]}),
        Rel("CAUSED_BY", ("Vulnerability", "CVE-2021-44228"), ("Weakness", "CWE-20"), {}),
        Rel("HAS_SCORE", ("Vulnerability", "CVE-2021-44228"), ("Score", "CVE-2021-44228_3.1"), {}),
        Rel("HAS_EPSS", ("Vulnerability", "CVE-2017-5645"), ("EpssScore", "e1"), {"weird`key": True}),
    ]
    return g


def barreja(g: Subgraph, seed: int) -> Subgraph:
    r = random.Random(seed)
    nodes = [Node(n.labels, dict(r.sample(list(n.props.items()), len(n.props)))) for n in g.nodes]
    rels = [Rel(x.type, x.start, x.end, dict(r.sample(list(x.props.items()), len(x.props)))) for x in g.rels]
    r.shuffle(nodes)
    r.shuffle(rels)
    return Subgraph(nodes, rels)


SEEDS = ["CVE-2017-5645", "CVE-2021-44228"]


def canon(g: Subgraph):
    """Forma comparable del contingut, independent de l'ordre."""
    ns = sorted((n.labels, X.maplit(n.props)) for n in g.nodes)
    rs = sorted((r.type, X.lit(list(r.start)), X.lit(list(r.end)), X.maplit(r.props)) for r in g.rels)
    return ns, rs


class Serialitzacio(unittest.TestCase):
    def test_mateixos_bytes_en_qualsevol_ordre(self):
        ref = X.serialise(petit(), SEEDS, "t")
        for s in range(20):
            self.assertEqual(X.serialise(barreja(petit(), s), SEEDS, "t"), ref)

    def test_anada_i_tornada(self):
        text = X.serialise(petit(), SEEDS, "t")
        g, schema = X.parse(text)
        self.assertEqual(canon(g), canon(petit()))
        self.assertEqual(X.serialise(g, SEEDS, "t"), text)
        self.assertIn("CALL db.awaitIndexes(300);", schema)

    def test_ordre_fix_de_les_seccions(self):
        lines = X.serialise(petit(), SEEDS, "t").splitlines()
        kinds = []
        for line in lines:
            k = ("comment" if line.startswith("//") else "schema" if line.startswith(("CREATE CONSTRAINT", "CREATE RANGE", "CALL"))
                 else "meta" if line.startswith("CREATE (") else "rels" if " AS r " in line else "nodes")
            if not kinds or kinds[-1] != k:
                kinds.append(k)
        self.assertEqual(kinds, ["comment", "schema", "nodes", "meta", "rels"])
        nodes = [ln for ln in lines if " AS p " in ln]
        self.assertIn("`Vulnerability`", nodes[0])  # ordre de KEYS, no alfabètic
        self.assertTrue(nodes[0].index("CVE-2017-5645") < nodes[0].index("CVE-2021-44228"))

    def test_propietats_per_nom(self):
        text = X.serialise(petit(), SEEDS, "t")
        self.assertIn('{`baseScore`:10.0,`n`:3,`scoreId`:"CVE-2021-44228_3.1",`version`:"3.1"}', text)

    def test_literals(self):
        self.assertEqual(X.lit(10.0), "10.0")
        self.assertEqual(X.lit(3), "3")
        self.assertEqual(X.lit(True), "true")
        self.assertEqual(X.lit('a"b\\c\nd'), '"a\\"b\\\\c\\nd"')
        self.assertEqual(X.lit("l·l à"), '"l·l à"')
        self.assertEqual(X.lit(Temporal("datetime", "2026-11-27T08:50:27Z")), 'datetime("2026-11-27T08:50:27Z")')
        self.assertEqual(X.ident("a`b"), "`a``b`")
        with self.assertRaises(ValueError):
            X.lit(float("nan"))
        with self.assertRaises(TypeError):
            X.lit(b"x")

    def test_temporal_i_floats_sobreviuen(self):
        g, _ = X.parse(X.serialise(petit(), SEEDS, "t"))
        meta = [n for n in g.nodes if n.labels == ("BuildMetadata",)][0]
        self.assertEqual(meta.props["buildTimestamp"], Temporal("datetime", "2026-11-27T08:50:27Z"))
        ep = [n for n in g.nodes if n.labels == ("EpssScore",)][0]
        self.assertEqual(ep.props["score"], 1e-05)
        self.assertIsInstance([n for n in g.nodes if n.labels == ("Score",)][0].props["baseScore"], float)

    def test_lots_de_500(self):
        g = petit()
        g.nodes += [Node(("Reference",), {"referenceUrl": f"https://x/{i:04d}"}) for i in range(1201)]
        lines = [ln for ln in X.serialise(g, SEEDS, "t").splitlines() if "CREATE (n:`Reference`)" in ln]
        self.assertEqual(len(lines), 3)
        self.assertEqual(sum(ln.count("referenceUrl") for ln in lines), 1201)

    def test_capcalera(self):
        head = X.serialise(petit(), SEEDS, "Subgraf del cas").splitlines()[:7]
        self.assertEqual(head[0], "// Subgraf del cas")
        self.assertEqual(head[1], "// Llavors (2): CVE-2017-5645, CVE-2021-44228")
        self.assertIn("buildTimestamp 2026-11-27T08:50:27Z", head[2])
        self.assertEqual(head[3], "// Contingut: 7 nodes, 4 relacions")

    def test_restriccions_nomes_de_les_etiquetes_presents(self):
        text = X.serialise(petit(), SEEDS, "t")
        self.assertIn("`Weakness_cweId`", text)
        self.assertNotIn("`Platform_cpeUri`", text)
        self.assertIn("`Score_version`", text)


class TallDelsCamins(unittest.TestCase):
    """CUT_QUERY: l'arbre de configuració es copia sencer, també on els criteris no arriben a cap Platform."""

    @staticmethod
    def camins() -> list[str]:
        cos = X.CUT_QUERY.split("CALL (v) {", 1)[1].split("\nWITH collect(p)", 1)[0]
        return [" ".join(b.split()).replace(") -[", ")-[").removesuffix(" }") for b in re.split(r"\n\s*UNION\s*\n", cos)]

    def test_nodes_de_configuracio_sense_plataforma(self):
        base = "MATCH p=(v)-[:HAS_CONFIGURATION]->(:VulnerabilityConfiguration)-[:HAS_NODE]->(:VulnerabilityConfigurationNode)"
        self.assertIn(base + " RETURN p", self.camins())

    def test_criteris_sense_plataforma(self):
        base = ("MATCH p=(v)-[:HAS_CONFIGURATION]->(:VulnerabilityConfiguration)-[:HAS_NODE]->(:VulnerabilityConfigurationNode)"
                "-[:MATCHES_CRITERIA]->(:PlatformConfiguration)")
        self.assertIn(base + " RETURN p", self.camins())
        self.assertIn(base + "-[:MATCHES_PLATFORM]->(:Platform) RETURN p", self.camins())

    def test_cap_relacio_nova_fora_dels_camins_coneguts(self):
        tipus = set(re.findall(r"\[:([A-Z_|]+)\]", X.CUT_QUERY))
        esperats = set(X.ONE_HOP.split("|")) | {"HAS_NODE", "MATCHES_CRITERIA", "MATCHES_PLATFORM",
                                                "DEMONSTRATED_BY", "IMPLEMENTS", "MITIGATED_BY"}
        self.assertEqual({t for x in tipus for t in x.split("|")}, esperats)


class Errors(unittest.TestCase):
    def test_clau_repetida(self):
        g = petit()
        g.nodes.append(Node(("Weakness",), {"cweId": "CWE-20"}))
        with self.assertRaisesRegex(ValueError, "clau repetida"):
            X.serialise(g, SEEDS, "t")

    def test_extrem_absent(self):
        g = petit()
        g.rels.append(Rel("CAUSED_BY", ("Vulnerability", "CVE-2017-5645"), ("Weakness", "CWE-502"), {}))
        with self.assertRaisesRegex(ValueError, "extrem"):
            X.serialise(g, SEEDS, "t")

    def test_sense_buildmetadata(self):
        g = petit()
        g.nodes = [n for n in g.nodes if n.labels != ("BuildMetadata",)]
        with self.assertRaisesRegex(ValueError, "BuildMetadata"):
            X.serialise(g, SEEDS, "t")

    def test_etiqueta_desconeguda(self):
        g = petit()
        g.nodes.append(Node(("Tactic",), {"tacticId": "TA0001"}))
        with self.assertRaisesRegex(ValueError, "KEYS"):
            X.serialise(g, SEEDS, "t")

    def test_linia_desconeguda(self):
        with self.assertRaises(ValueError):
            X.parse("MATCH (n) DETACH DELETE n;\n")


class Llavors(unittest.TestCase):
    def test_ordena_i_treu_repetits(self):
        self.assertEqual(X.read_seeds("CVE-2021-44228, CVE-2017-5645,CVE-2021-44228", None), SEEDS)

    def test_fitxer_amb_comentaris(self):
        import os
        import tempfile

        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
            f.write("# cas\nCVE-2021-44228  # Log4Shell\n\nCVE-2017-5645\n")
        try:
            self.assertEqual(X.read_seeds(None, f.name), SEEDS)
        finally:
            os.unlink(f.name)

    def test_identificador_no_valid(self):
        with self.assertRaises(SystemExit):
            X.read_seeds("CVE-2021-44228;DROP", None)


class ValorsDelDriver(unittest.TestCase):
    def test_dates(self):
        try:
            from neo4j import time as nt
            import pytz
        except ImportError:
            self.skipTest("cal el paquet neo4j")
        self.assertEqual(X.convert(nt.DateTime(2026, 9, 27, 23, 59, 9, 0, tzinfo=pytz.utc)),
                         Temporal("datetime", "2026-09-27T23:59:09Z"))
        self.assertEqual(X.convert(nt.DateTime(2026, 1, 2, 3, 4, 5, 120000000, tzinfo=pytz.FixedOffset(120))),
                         Temporal("datetime", "2026-01-02T03:04:05.12+02:00"))
        self.assertEqual(X.convert(nt.DateTime(2026, 1, 2, 3, 4, 5, 500000000)),
                         Temporal("localdatetime", "2026-01-02T03:04:05.5"))
        self.assertEqual(X.convert(nt.Date(2026, 1, 2)), Temporal("date", "2026-01-02"))
        self.assertEqual(X.convert([1, "a"]), [1, "a"])


if __name__ == "__main__":
    unittest.main()
