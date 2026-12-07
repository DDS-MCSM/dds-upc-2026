# Exercise 3 — Visual exploration of the case

**Session 4 · Per team (3–4 people) · 20 min in class, the rest at home**
**Deliverable:** an `.Rmd` file and its `.html` in the team repo (that of one of the members, the same as for 2b), with a `commit` that contains them. It is submitted on the same day as the bridge exercise (09/12, 23:59).

## What you have to do

Look at the course case with **plots**, not with tables. You start from exercise 2b: you already have the case (Log4Shell and the control CVE) and the platform count; **do not redo them**, reuse them. Then you make **at least three plots with `ggplot2`** on `cve.nist` and interpret them.

The report has to knit (`knit`) in a single pass, from a fresh R session, as in exercises 1 and 2.

## Starting point

- The course template (`templates/dds-template.en.Rmd`) and `mitre` from the `dds-2026` branch (`packageVersion("mitre")` must return `1.0.0.9100`). Packages: `tidyverse` (it brings `ggplot2`, `dplyr`, `tidyr`, `stringr`) and `lubridate`.
- To look up R Markdown syntax (YAML header, *chunks*, options), use the [Posit cheatsheet](https://opensource.posit.co/resources/cheatsheets/rmarkdown/rmarkdown.pdf).
- **The case table from 2b.** Copy into your `.Rmd` the `cas` and `plataformes` *chunks* of exercise 2b (filtering `cve.nist` to `CVE-2021-44228` and `CVE-2017-5645`, and counting the `apache:log4j` entries with `str_count()`). It is the entry point: it is not redone here. (`cas` and `plataformes` are the Catalan words for “case” and “platforms”: they are only chunk names, the same in the three languages.)
- **Columns you will use** (all of them are in `cve.nist`):

  | Column | Content |
  |---|---|
  | `cvss3.score` | CVSS v3 score (0–10); `NA` if the CVE has none |
  | `cvss3.vector` | the vector of the score (`CVSS:3.1/AV:N/AC:L/…`); it is in S4 and in the bridge exercise, here it is optional |
  | `published.date` | publication date and time (time zone: convert it to UTC, as in S2) |
  | `description` | text of the description |
  | `problem.type` | string with the CWEs (`["CWE-20","CWE-400","CWE-502"]`) |

## The plots

Three plots, one for each question. Each one with a **title, axis labels with units** and the type of plot that matches the type of variable (one quantitative variable: histogram; one quantitative variable by category: box plot; time on the X axis: points or line).

1. **The CVSS of Log4Shell against the global distribution.** Distribution of `cvss3.score` for all CVEs with a score, with the position of the two CVEs of the case marked. Remove the `NA`s and explain in one sentence how many there are.
2. **The CVEs that share CWEs with the case.** Turn `problem.type` into one row per CVE–CWE pair (the same regular expression as in 2b and `tidyr::unnest_longer()`), keep the CWEs of Log4Shell and look at the CVSS score of the CVEs of **each** CWE, with the two CVEs of the case highlighted.
3. **The timeline of the CVEs that mention `log4j`.** Filter `description` with `grepl("log4j", description, ignore.case = TRUE)` and plot them by publication date, with the score on the Y axis and the two CVEs of the case labelled.

*A fourth plot is optional* (it does not add points, but the lecturer will read it): for example, the same plot 3 coloured by whether the vulnerable configuration includes `apache:log4j` (the count from 2b applied to all the CVEs of the filter).

## Questions you have to answer in the text

One sentence per plot, in two parts: **what you see** and **what cannot be concluded**. All figures with inline code (no number typed by hand).

- Plot 1: how many CVEs have exactly the score of Log4Shell, and what % of the CVEs with a score have 9.0 or more?
- Plot 2: how many CVEs share at least one CWE with Log4Shell? How many share all three?
- Plot 3: how many CVEs mention `log4j`? How many are published between December 2021 and January 2022? Are they all there because they affect Log4j?
- *A plot suggests three new ones.* Write **one** question that the plot that surprised you most leaves open.

## What the deliverable contains

| Section | Content |
|---|---|
| Input | The `cas` and `plataformes` *chunks* from 2b, reused |
| Plots | The three (or four) plots, with the code visible (`echo = TRUE`) |
| Text | The answers above, with honest limitations |
| Provenance | `sessionInfo()` with the version of `mitre` and of `ggplot2` |

## How it is validated

1. Close RStudio, open it again, **Knit**. If it fails or the result changes, it is not reproducible.
2. Someone else in the team must be able to do the same with the repo and get the same HTML except for the date.
3. Each plot can be understood **without reading the code**: title, axes with units, legend if there is colour.

## Criteria

| Criterion | Weight |
|---|---|
| Knits without errors from a fresh session | 20 % |
| Plot 1 · CVSS of the case against the distribution: suitable geom, `NA`s handled, cases marked, title and axes | 15 % |
| Plot 2 · CVEs with the same CWEs: data in tidy rows, one group per CWE, cases highlighted | 15 % |
| Plot 3 · Timeline of the `log4j` CVEs: date in UTC, cases labelled, correct text filter | 15 % |
| Input: reuses the case table from 2b (does not redo it) | 10 % |
| Reading: per plot, what you see and what cannot be concluded; figures with inline code | 15 % |
| Reproducibility and versioning: no absolute paths or hand-typed figures, with a `commit` | 10 % |

## Submission and assessment

- **Deadline:** Wednesday 09/12/2026 (the same day as the bridge exercise), 23:59.
- **How:** follow “Com es lliura cada exercici” in the README of the student repository (the README is in Catalan; in short: private repo, the lecturer as a collaborator, and the link to the *commit* sent as a campus message (My_Tech_Space > Missatges) with the subject `[DDS] S4-E3 Team name`).
- **Assessment:** this exercise is 20 % of **Practical 1**, which is worth 20 % of the course. Practical 1 is made up of exercise 1 (S2, 20 %), exercise 2 (S3, 30 %), exercise 3 (S4, 20 %) and the bridge exercise (30 %).

This deliverable continues 2b and prepares the bridge exercise.
