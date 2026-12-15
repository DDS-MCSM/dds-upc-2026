# Exercise 3 — With and without grounding

**Session 7 · In teams · 15 min in class (21:00–21:15), the rest at home**
**Deliverable:** the filled-in `.Rmd` template and its `.html` in the team repo, with a `commit` that contains them, **before Thursday 17 December, 18:30**. The three columns of this exercise are the starting point of the last session.

## What you have to do

In the bridge exercise you answered five questions about the case **with the `mitre` graph only**; in exercise 1 you asked them to **a language model on its own**. Now you ask them to a **knowledge graph**: the case subgraph extracted from the published KGCS graph (`dataset-v1.2.1`). You can query it with the explorer, with nothing to install, or loaded into Neo4j on your laptop (guide at `07-S7/acces/guia-acces-kgcs.md`). Same two CVEs: `CVE-2021-44228` (Log4Shell) and `CVE-2017-5645` (the control).

For each question and each CVE you must give **three things**: the graph's answer, the **exact query** that produced it and the **identifiers** it returned. Then put the answer next to the other two columns (bridge and model on its own) and look for where the graph does **not** answer.

## Starting point

- **The graph.** The case subgraph. With nothing to install: the explorer (`07-S7/acces/explorer-kgcs-cas.html`), which opens in the browser. With Neo4j: `kgcs-cas.dump` (release `kgcs-cas-1.0.0`) loaded following the guide; in that case, check before you start that the test query returns `cve = 2 · cwe = 4 · capec = 55 · tecniques = 7 · d3fend = 29 · plataformes = 1836`. If it does not, it is not the case graph.
- **The graph version.** In the explorer it is in the header; with Neo4j, query 6 of the reference queries (`MATCH (b:BuildMetadata) …`). It must say `specVersion` 1.2.1 and `buildTimestamp` 2026-11-27. Write it in `params$versio_graf` of the template: **without a version, no answer from the graph can be cited**.
- **The template.** `kit/exercici-3-plantilla.en.Rmd` ([link](../../kit/exercici-3-plantilla.en.Rmd)). Copy it to the team folder; it carries the collapsible statement, the KGCS table with fixed columns, the check of the 10 rows and the three-column table. Two notes on the template: where it says "the KGCS graph", it means your case subgraph (same `BuildMetadata` version); and the key of the CVE node is **`cveId`** (`MATCH (v:Vulnerability {cveId: 'CVE-2021-44228'})`), not `id` as in the example row.
- **The other two columns.** `taula_pont.csv` from your bridge exercise (`04-S4/pont/`) and `taula-errors.csv` from your exercise 1, next to the `.Rmd`. If you do not have one of them, the template says so and the column stays empty: hand in anyway.
- **The reference queries.** `07-S7/exercici-3/consultes-referencia.cypher`: one per question (question 4 has two versions). They are the safety net, not the starting point: see "How to do it".

## The five questions

They are the ones from the bridge and from exercise 1, with the same wording.

| # | Question | In the graph, the expected chain |
|---|---|---|
| 1 | Which CWEs does the CVE have? | `Vulnerability` –`CAUSED_BY`→ `Weakness` |
| 2 | Which attack patterns (CAPEC) demonstrate these CWEs? | `Weakness` –`DEMONSTRATED_BY`→ `AttackPattern` |
| 3 | Which ATT&CK techniques implement these patterns? | `AttackPattern` –`IMPLEMENTS`→ `Technique` |
| 4 | Which products/platforms (CPE) are affected? | `Vulnerability` –`HAS_CONFIGURATION`→ … –`MATCHES_PLATFORM`→ `Platform` (four hops), or `AFFECTS` (two hops) |
| 5 | Which mitigations or defences are linked? | `Technique` –`MITIGATED_BY`→ `DefensiveTechnique` |

Node keys: `cveId`, `cweId`, `capecId`, `attackId`, `d3fendId`. The full schema (labels and relationships of the subgraph) is in the access guide, step 2.

## How to do it

There are three ways. Say which one you used in `params$acces`.

1. **Explorer (`07-S7/acces/explorer-kgcs-cas.html`).** Nothing to install: it opens in the browser and works offline. It answers the five questions and shows the graph version, but it does not run Cypher: in the `consulta` column put the matching reference query and in `acces` "explorer".
2. **Neo4j Browser (`http://localhost:7474`).** If you have the subgraph loaded. You write the Cypher yourselves. The reference queries are the starting point; change them if needed and note the version you ran.
3. **MCP (`mcp-neo4j-cypher`) with an assistant.** If you have the subgraph loaded and an assistant with MCP. You ask the question in natural language and **it generates the Cypher** and runs it against your graph. Copy into the deliverable the query as it was run (it shows in the tool call), not your question. If the assistant answers without running any query, the answer **does not count**: ask it to run one. **`get_neo4j_schema` fails** with this combination of versions (the guide says so): if the assistant needs the schema, give it the labels and keys from the table above.

Rules that hold for all three ways:

- **Every answer carries the chain.** If an answer does not say which relationships it went through, it is not a grounded answer. The graph has no `Vulnerability → Technique` edge: an answer that skips CWE and CAPEC is made up.
- **Empty does not mean safe.** A query that returns zero rows means the graph **does not have that link**, not that it does not exist. You record it as an answer, with the query.
- **Split the CVEs** or the questions among you. One person runs, another checks the identifiers against the bridge column.
- **Watch the assistant.** If it writes a label or a relationship that is not in the schema (`CWE`, `HAS_CWE`, `Mitigation`, `cve_id`…), two things can happen: a syntax error or an empty result that looks like "there is nothing". Both go to the "made-up query" section. To check the schema without the tool that fails: `CALL db.labels()` and `CALL db.relationshipTypes()` in the Browser.

## What is the same and what is different compared with the full graph

In class the live traversal is done on the full published KGCS graph (7.2 million nodes); you work on the subgraph (2,993 nodes). For the five questions about the two CVEs **the answers are identical** (same identifiers, same counts: 51/3/1/0 CAPEC per CWE, 7 techniques, 29 defences, 1,836 and 1,813 platforms, 332 for the control). The subgraph is deliberately smaller in everything that is not the case: there is no other CVE (you cannot ask "how many CVEs share CWE-502"; in the full graph there are 3,753), nor CAR, SHIELD, Engage, tactics, sub-techniques, CAPEC consequences or the ATLAS module. If a question of yours needs any of that, the graph will answer empty: it is a limit of the subgraph, not of the case, and you must say so. One difference that is **not** due to the subgraph but to the model: the KGCS graph does not have the CWE → CWE hierarchy that `mitre` had, so the "alternative path in 5 steps" you found for the control in the bridge exercise does not exist anywhere here.

## The case where the graph does not answer

You must document **at least one**. The natural candidate: the mitigations (or the CAPEC patterns) of `CWE-917`, which has zero `DEMONSTRATED_BY` in the graph. But the control gives some too: `CAPEC-586` implements no technique, and `CVE-2017-5645` has no defence through the chain. For each case: the question, what the graph returns (nothing? a part?), the query, and **why** (the source lacks coverage, the link does not exist, the data is not current, the schema does not model what you ask, the subgraph does not include it).

## What the deliverable carries

| Section | Content |
|---|---|
| Graph version and access | `BuildMetadata` (`specVersion`, `buildTimestamp`) and the way (`MCP`, `Browser`, `explorer`) |
| Columns 1 and 2 | The bridge table and the summary of the error table, as the template reads them |
| Column 3 (KGCS) | Ten rows: CVE, question, answer, `n`, identifiers, exact query, `cap_resposta` |
| Three-column table | Manual traversal / LLM on its own / KGCS, per question and per CVE, with one sentence of reading per question |
| Case where the graph does not answer | At least one, with the query and the reason |
| Made-up query | If you used an assistant: its query, what did not exist, what happened and how you fixed it; or "none" and what you looked at to know. With the explorer or the Browser, "not applicable" |
| Reading and limitations | What the graph gains (identifiers, relationships, provenance) and what it does not solve (coverage, currency, latency, cost); figures with inline code |
| Provenance | `sessionInfo()` and the graph version, as the final chunk prints them |

## How it is validated

1. Close RStudio, open it again, **Knit**. It must knit with no errors and no template warnings (`EXEMPLE` rows, missing rows, empty graph version).
2. Every row of the KGCS column can be repeated: someone else in the team runs the query as it is in the deliverable and gets the same identifiers.
3. **No Neo4j password** and no absolute path in the file or in the repo.

## Criteria

| Criterion | Weight |
|---|---|
| Knits with no errors from a new session | 10 % |
| Graph version (`BuildMetadata`) and provenance: every KGCS answer with identifiers and query | 20 % |
| Complete three-column table: five questions × two CVEs | 25 % |
| Case where the graph does not answer: the question, what it returns and why (coverage, missing link, currency…) | 20 % |
| Made-up query (or why there was none) | 10 % |
| Reading: what the graph gains, what it does not solve; figures with inline code | 10 % |
| Reproducibility: no credentials or absolute paths, with a `commit` | 5 % |

**Assessment:** this exercise is part of **Practical 2** (25 % of the course), with the exercises of the other two sessions of S5–S7.

**Delivery notice:** send the link to the *commit* to the teacher through the campus messenger (My_Tech_Space > Missatges), with the subject `[DDS] S7-E3 Team name`.
