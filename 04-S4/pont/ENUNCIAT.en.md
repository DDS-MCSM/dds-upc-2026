# Bridge exercise S4 → S5 — The graph of the case

**Per team (3–4 people) · week of 7/12 · submission: Wednesday 09/12, 23:59**
**Deliverable:** an `.Rmd` file and its `.html` in the team repo (that of one of the members, the same as for 2b), with a `commit` that contains them. It is submitted on the same day as exercise 3.

## What you have to do

In Part 1 you have handled the case with tables and plots. Here you handle it as a **graph**: the standards (CVE, CWE, CAPEC, ATT&CK, CPE and the defences) are nodes, and the relationships between them are edges. You build the graph of the case, traverse it from two CVEs (`CVE-2021-44228`, Log4Shell, and `CVE-2017-5645`, the control CVE) and answer **five fixed questions, with the graph only**. For each question you have to say whether the graph gets there or not.

This table is the **baseline of exercise 1 of S5**, which contrasts a language model with it, and it is compared with the KGCS knowledge graph in S7. Keep it safe.

The report has to knit (`knit`) in a single pass, from a fresh R session.

## Starting point

- Template: `plantilla-pont.en.Rmd` (made from `templates/dds-template.Rmd`). It has Step 0 already written and the other sections with *chunks* marked `eval = FALSE`: you write the code in them and remove `eval = FALSE`.
- To look up R Markdown syntax (YAML header, *chunks*, options), use the [Posit cheatsheet](https://opensource.posit.co/resources/cheatsheets/rmarkdown/rmarkdown.pdf).
- `mitre` from the `dds-2026` branch (`packageVersion("mitre")` must return `1.0.0.9100`). Packages: `tidyverse` and `igraph` (it comes with `mitre`).
- **Memory.** `build_network()` with the full tables takes ≈ 8 s and reaches ≈ 1.5 GB of memory (measured on Windows, R 4.6, on the lecturer's computer). Close what you are not using; with less than 4 GB free it may fail. If it fails because of memory, tell the lecturer: it is not a problem with your code.

## Step 0 (compulsory) — The case's `standards` list

`build_network()` **without arguments is no use**: it uses a random internal sample (≈ 0.2 % of the CVEs, 30 % of CWEs and CAPECs) that does not contain the case and where the chain is broken. You have to build your own `standards` list from the full tables and pass it to `build_network(standards = …)`.

**Rule:** only **CVEs and CPEs are filtered**. CWE, CAPEC, ATT&CK, SHIELD, Engage and CAR are passed **complete**, with the element names of the package's `data-raw/build_data.R`.

- CVE: `CVE-2021-44228`, `CVE-2017-5645` and the CVEs with `log4j` in `description`.
- CPE: `product == "log4j"`.

The code is the one from S4. **Copy it as it is**; do not change it (if you change it, the graph will not be the graph of the case). Its comments are in Catalan and are part of the copied code; the paragraph after the block explains them:

```r
library(mitre)
cve <- dplyr::filter(cve.nist, cve.id %in% c("CVE-2021-44228", "CVE-2017-5645") |
                     grepl("log4j", description, ignore.case = TRUE))
# Sentinelles: build_cve2cwe_edges() (dds-2026) buida TOTES les arestes CVE-CWE si el conjunt
# no té cap 'NVD-CWE-noinfo' ni cap 'NVD-CWE-Other'. Les sentinelles no tenen arestes i el graf les descarta.
sent <- cve.nist[cve.nist$problem.type %in% c('["NVD-CWE-noinfo"]', '["NVD-CWE-Other"]') &
                 !cve.nist$cve.id %in% cve$cve.id, ]
cve <- rbind(cve, sent[!duplicated(sent$problem.type), ])
cpe <- dplyr::filter(cpe.nist, product == "log4j")
s <- list(
  cpe   = list(cpe.nist = cpe),
  cve   = list(cve.nist = cve),
  cwe   = list(cwe.views = cwe.views, cwe.categories = cwe.categories, cwe.weaknesses = cwe.weaknesses),
  capec = list(capec.views = capec.views, capec.categories = capec.categories,
               capec.patterns = capec.patterns, capec.relations = capec.relations),
  attck = list(attck.tactics = attck.tactics, attck.techniques = attck.techniques,
               attck.mitigations = attck.mitigations, attck.groups = attck.groups,
               attck.software = attck.software, attck.data_component = attck.data_component,
               attck.data_relations = attck.data_relations, attck.relations = attck.relations),
  shield = list(shield.tactics = shield.tactics, shield.techniques = shield.techniques,
                shield.procedures = shield.procedures, shield.use_cases = shield.use_cases,
                shield.opportunities = shield.opportunities, shield.relations = shield.relations),
  engage = list(engage.goals = engage.goals, engage.approaches = engage.approaches,
                engage.activities = engage.activities, engage.av = engage.av, engage.relations = engage.relations),
  car = list(car.analytics = car.analytics, car.model = car.model, car.coverage = car.coverage,
             car.implementations = car.implementations, car.sensors = car.sensors, car.relations = car.relations)
)
# build_capec_nodes() i build_cwe2cwe_edges() (dds-2026) llegeixen el 'standards' del paquet (la mostra)
# i no l'argument: sense això, CAPEC i CWE-CWE surten de la mostra i la cadena es trenca.
utils::assignInNamespace("standards", s, ns = "mitre")
net <- build_network(standards = s, as_igraph = TRUE)
```

**Why there are three lines you did not expect** (the sentinels of `cve` and `assignInNamespace`). `build_network()` in the `dds-2026` branch has two bugs that only show up with your own list: (1) if the set of CVEs has no `NVD-CWE-Other`, it deletes **all** the CVE → CWE edges; (2) it reads the CAPEC nodes and the CWE-CWE edges from the package's `standards` (the sample) and not from the argument. These lines avoid that in class; you do not need to modify them or fix the package.

**Step 0 check.** The graph must have **4,145 nodes and 30,230 edges**. If not, the list is not the one of the case: stop and review it before going on. Also write down the time and the memory it took on your team's computer (the template has the code for the time and the R *heap*).

`igraph` nodes carry the identifier (`CVE-2021-44228`, `CWE-20`, `T1574.007`…) in `V(net)$label`; `name` is an internal number. The family is `V(net)$group` (`cve`, `cwe`, `capec`, `attck`, `cpe`, `shield`, `engage`, `car`) and the type `V(net)$type`.

## What the report delivers

1. **(a) The subgraph of the case.** The two CVEs and what reaches them in three steps; nodes and edges, by family.
2. **(b) The lists found.** The CWEs, the CAPECs and the ATT&CK techniques that the CVE → CWE → CAPEC → ATT&CK chain finds for each CVE.
3. **(c) The five questions**, for **both** CVEs:

   | # | Question |
   |---|---|
   | 1 | Which CWEs does the CVE have? |
   | 2 | Which attack patterns (CAPEC) demonstrate those CWEs? |
   | 3 | Which ATT&CK techniques implement those patterns? |
   | 4 | Which products/platforms (CPE) are affected? |
   | 5 | Which mitigations or defences are linked? |

4. **A baseline table** (`taula_pont`): one row per CVE and question, with the columns `cve`, `pregunta`, `n`, `el graf hi arriba?` and `elements`, **also saved to `taula_pont.csv`** next to the `.Rmd` (`readr::write_csv(taula_pont, "taula_pont.csv")`) and pushed to the repo: the exercises of S5 and S7 read it with this name. (The object and column names are in Catalan and stay as they are in the three languages: `taula_pont` = “bridge table”, `pregunta` = “question”, `el graf hi arriba?` = “does the graph get there?”.)
5. **Reading**: per question, what the graph says and what cannot be concluded.

## With the graph only, and what “gets there” means

The answers to (c) must come from `igraph` (`neighbors()`, `adjacent_vertices()`, `neighborhood()`, `distances()`, `shortest_paths()`), **not** from filtering `cve.nist` or any other table again. The tables only come in at Step 0.

For each question and each CVE, the answer has **three possible states**, and all three are valid answers if they are true:

- **Yes, it gets there:** the graph gives elements for this hop. Say how many and which.
- **No, it does not get there:** the graph gives nothing for this hop. Say how far the chain gets (the last hop with elements) and **why you think it stops** (is an edge missing? does the source not link it?).
- **It gets there by another path:** the expected chain is not there, but the graph still connects the CVE with the answer by another route. **Measure it:** the minimum distance (`igraph::distances()`), which way the path goes (`igraph::shortest_paths()`) and whether that path is *evidence about this CVE* or *inheritance* from a more general category. A short distance and a long one are not the same answer.

Two hints about the direction of the edges: questions 1–4 are answered by following the edges outwards (`mode = "out"`), but some defences (question 5) hang from the techniques in the **incoming** direction (`mode = "in"`). A “no defence” answer may come from having looked in one direction only.

Answering “no” because the code returned nothing, without looking at why, does not count.

## What the deliverable contains

| Section | Content |
|---|---|
| Objective and data | One sentence with the question; package, version and tables; date of the data |
| Step 0 | The `standards` list identical to the one in this brief, with the 4,145 / 30,230 check and the cost (time, memory) on your team's computer |
| (a), (b) | The subgraph and the lists, with the code visible (`echo = TRUE`) |
| (c) | The five questions × two CVEs, each one with its state (yes / no / another path) |
| Baseline table | `taula_pont`, one row per CVE and question, and the `taula_pont.csv` file in the repo |
| Reading and limitations | What cannot be concluded; figures with inline code |
| Provenance | `sessionInfo()` with the version of `mitre` and of `igraph` |

## How it is validated

1. Close RStudio, open it again, **Knit**. If it fails or the result changes, it is not reproducible.
2. Someone else in the team must be able to do the same with the repo and get the same HTML except for the date.
3. Step 0 is compared with the list in this brief: it must be the same.

## Criteria

| Criterion | Weight |
|---|---|
| Knits without errors from a fresh session | 15 % |
| Step 0: list identical to the one in the brief, 4,145 / 30,230 check and cost written down | 15 % |
| (a) and (b): subgraph and lists of CWEs, CAPECs and techniques | 15 % |
| (c): the five questions × two CVEs, with the graph only, with the correct figure | 25 % |
| (c): for each one, the honest state (yes / no / another path), and the control case handled with judgement | 15 % |
| Baseline table: requested shape and reusable | 5 % |
| Reading and limitations: what cannot be concluded; figures with inline code | 5 % |
| Reproducibility and versioning: no absolute paths or hand-typed figures, with a `commit` | 5 % |

## Submission and assessment

- **Deadline:** Wednesday 09/12/2026, 23:59.
- **How:** follow “Com es lliura cada exercici” in the README of the student repository (the README is in Catalan; in short: private repo, the lecturer as a collaborator, and the link to the *commit* sent as a campus message (My_Tech_Space > Missatges) with the subject `[DDS] S4-PONT Team name`).
- **Assessment:** this exercise is 30 % of **Practical 1**, which is worth 20 % of the course. Practical 1 is made up of exercise 1 (S2, 20 %), exercise 2 (S3, 30 %), exercise 3 (S4, 20 %) and the bridge exercise (30 %).

Exercise 3 (S4) prepares it; exercise 1 of S5 picks it up.
