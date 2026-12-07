# Exercise 2 — The inventory and the case

**Session 3 · 2a individual, 2b per team (3–4 people) · 2a: 25 min in class · 2b: 30 min in class, the rest at home**
**Deliverable:** two reports, each with its `.Rmd`, its `.html` and a `commit`: **2a** in your personal repo; **2b**, one per team, in the repo of one of the members (the “team repo”).
**Submission:** Sunday 06/12/2026, 23:59 · Practical 1 (see “Submission and assessment” at the end).

## What you have to do

Two tasks with different data and a shared conclusion:

- **2a (individual).** Turn the software inventory of your laptop (a JSON file) into a **tidy** data frame.
- **2b (per team).** Describe Log4Shell and its control CVE with the `mitre` data, and then **match your inventory against the CPEs** and measure how much of it stays unmatched.

Each report has to knit (`knit`) in a single pass, from a fresh R session, as in exercise 1.

## Starting point

- The course template (`templates/dds-template.en.Rmd`) and `mitre` from the `dds-2026` branch (`packageVersion("mitre")` must return `1.0.0.9100`). The same kit as in exercise 1.
- To look up R Markdown syntax (YAML header, *chunks*, options), use the [Posit cheatsheet](https://opensource.posit.co/resources/cheatsheets/rmarkdown/rmarkdown.pdf).
- Packages: `jsonlite`, `tidyr`, `dplyr`, `stringr` (all of this comes with `tidyverse`, plus `jsonlite`).
- **The inventory.** Two options:
  1. **Your own inventory (recommended):** run `03-S3/tools/collect-software.ps1` on your Windows laptop before class. The instructions, what it collects and what it does not, and the privacy rule are in [`03-S3/tools/README.en.md`](../tools/README.en.md). Result: `outputs\raw-software.json`.
  2. **The anonymous sample** (82 programs from a Windows PC): `03-S3/tools/data-sample/inventory-sample.json`. This is the way to go if you have macOS or Linux, or do not want to run anything.

**Rule: the JSON is not uploaded anywhere.** The inventory is a profile of your machine and of you. The file stays on your laptop. The `.gitignore` of the student repository excludes it, but **your personal repo has none until you add it**: copy `templates/personal-repo.gitignore` into it with the name `.gitignore` before the first `commit`. Only **aggregates** (counts, percentages) and **a sample of 20 rows chosen by you** go into the deliverable; never the full raw titles.

Put the inventory path in a YAML parameter (`params: inventari: ...`) and make it **relative**: that way, switching from the sample to your inventory means changing one line, and the project stays portable (no `C:\...`, no `setwd()`). (`inventari` is the Catalan word for “inventory”: it is only a name, and the code is the same in the three languages.)

## 2a — From the inventory to a tidy data frame

The JSON has five blocks: `CollectedAt`, `Tools` (command-line tools), `Appx` (Store packages), `Programs` (installed programs) and `Errors`. Read it with `jsonlite::fromJSON()`.

1. **One row per program.** Combine `Programs` and `Appx` into **a single** data frame with these columns:

   | Column | Content |
   |---|---|
   | `vendor` | the publisher, from `Publisher`, cleaned |
   | `product` | the name, from `DisplayName` (or `Name` in `Appx`), without version or architecture |
   | `version` | `DisplayVersion` (or `Version`) |
   | `source` | `programs` or `appx` |

   Hints: `Tools` does not go in. In `Appx` the publisher is a certificate (`CN=…, O=…, L=…`): `tidyr::extract()` or a regular expression gets the organisation out of it. `tidyr::unnest()` can stack two tables.
2. **Cleaning.** `product` must not carry the version (`7-Zip 26.05 (x64 edition)` → `7-zip`) or the architecture (`x64`, `64-bit`). Write the rules as functions and say in the text which ones they are.
3. **The hard cases stay.** Any field can be `null` (`NA` in R): rows are not deleted and values are not invented. `Errors` may come empty and that is not a problem.
4. **Describe the result** with three figures (all with inline code): how many rows, how many of each `source`, how many with `vendor` or `version` as `NA`.

With your own inventory the result has **the same format** as with the sample: the same four columns.

## 2b — The case and the match with CPE

### The case (Log4Shell and the control)

Filter `cve.nist` to `CVE-2021-44228` and `CVE-2017-5645`.

1. **CWE.** Extract them from `problem.type` with `stringr::str_extract_all(problem.type, "CWE-\\d+")`; keep **one row per CVE–CWE pair** (`tidyr::unnest_longer()`) and add the name of each CWE from `mitre::cwe.weaknesses`.
2. **Platforms.** Count the `apache:log4j` entries of each CVE with `str_count(vulnerable.configuration, "cpe:2.3:a:apache:log4j")`. **Do not parse the JSON**: Log4Shell has about 49 KB of it, and counting the string is enough. Explain in one sentence what this number really counts.
3. **Severity.** CVSS v3 (`cvss3.score`, `cvss3.severity`).
4. **Case table:** CVE, CWE, platforms (`apache:log4j`) and CVSS, with `knitr::kable()`.

### The inventory and `cpe.nist`

2b is **a single report per team**, but each inventory stays on its owner's laptop. The team report starts from the 2a code of one of the members (copy its reading and cleaning *chunks*) and has to knit with the **public sample** (`params$inventari` points to it by default). Then each member knits it on their own laptop with their own inventory and brings to the team **only their two percentages**; the report collects them in a table (a hand-written `tibble`, one row per member). They are the only figures in the report that do not come from code: say so in the text.

`cpe.nist` has 1.39 million rows (one per version) and takes about 400 MB in memory. **Do not join against it directly.**

1. Reduce it to unique pairs: `distinct(cpe.nist, vendor, product)` (about 140,000).
2. Write the inventory's `vendor` and `product` the way CPE does (lower case, underscores) and do a `left_join` of the 2a inventory with these pairs.
3. Compute the **% of matched rows** (those with a pair in CPE) and, separately, the % of rows where **at least the vendor** exists in CPE.
4. **A result where most rows end up as `NA` is the expected one.** It is not an error: it is the starting point of S6. The point here is to **measure it and explain it**, not to fix it.

## Questions you have to answer in the text

- How many CWEs does each CVE of the case cite? Which one is shared? (Figures with inline code.)
- How many `apache:log4j` entries does each CVE have, and why does that not mean “how many vulnerable products”?
- What % of the inventory rows match a CPE *vendor-product* pair, and what % have at least the vendor in CPE? What does the difference tell you?
- Give **three concrete reasons**, with examples from your inventory, why a title does not match.
- *Whose inventory is this?* What does it say about you and what can you publish? (Two sentences.)

## What the deliverable contains

| Section | Content |
|---|---|
| 2a (individual) | The tidy data frame: **structure** (`str()` or `glimpse()`), counts and a **sample of 20 rows chosen by you** (with one line on why you chose them). No table with the whole inventory |
| 2b (per team) | The case table (CVE, CWE with name, platforms, CVSS) and the % of rows matched with CPE: computed with the sample, plus the table with each member's percentages |
| Text | The answers above, with honest limitations |
| Provenance | `sessionInfo()` with the `mitre` version; `params$inventari` without an absolute path |

The deliverable **does not include** the raw titles of the inventory, the JSON, or the user or machine name.

## The privacy rules, applied

| Rule | Check |
|---|---|
| The JSON is not uploaded | `git status` shows neither `outputs/` nor any inventory `.json`; the repo has the `.gitignore` from `templates/personal-repo.gitignore` |
| Only aggregates and 20 chosen rows | No `print(inventari)` or full table in the `.html` |
| No absolute path | `params$inventari` is relative; no drive or user-folder path in the text |

## How it is validated

1. Close RStudio, open it again, **Knit**. If it fails or the result changes, it is not reproducible.
2. Switch `params$inventari` from the sample to your JSON (or the other way round): the report has to knit the same way, with other figures.
3. Someone else has to be able to do the same with your repo (with the sample, which is public) and get the same HTML except for the date.

## Criteria

| Criterion | Weight |
|---|---|
| Knits without errors from a fresh session, with the sample and with your own inventory | 20 % |
| 2a · Tidy data frame: one row per program, four columns, `source`, cleaning with written rules | 25 % |
| 2b · Correct case table: CWE with name, `apache:log4j` platforms, CVSS | 20 % |
| 2b · Match with CPE: join against unique pairs, % of matched rows and diagnosis | 15 % |
| Interpretation: why so few match and what the inventory says about you | 10 % |
| Privacy and versioning: no JSON or raw titles, no absolute paths, with a `commit` | 10 % |

## Submission and assessment

- **Deadline:** Sunday 06/12/2026, 23:59.
- **How:** follow “Com es lliura cada exercici” in the README of the student repository (the README is in Catalan; in short: private repo, the lecturer as a collaborator, and the link to the *commit* sent as a campus message (My_Tech_Space > Missatges) with the subject `[DDS] S3-E2 Name Surname` for 2a and `[DDS] S3-E2 Team name` for 2b).
- **Assessment:** this exercise is 30 % of **Practical 1**, which is worth 20 % of the course. Practical 1 is made up of exercise 1 (S2, 20 %), exercise 2 (S3, 30 %), exercise 3 (S4, 20 %) and the bridge exercise (30 %).

This deliverable is the input for S4 and for the bridge exercise.
