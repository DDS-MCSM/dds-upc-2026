# Exercise 1 — Your first reproducible report

**Session 2 · Individual · 90 min (1a: 15 min in class, 1b: 30 min in class, the rest at home)**
**Deliverable:** an `.Rmd` file and its `.html` in your personal repo, with a `commit` that contains them.
**Submission:** Wednesday 02/12/2026, 23:59 · Practical 1 (see “Submission and assessment” at the end).

## What you have to do

Build an R Markdown report that answers three questions with real vulnerability data. The report has to knit (`knit`) to HTML **in a single pass**, without touching anything by hand, from a fresh R session.

## Starting point

Use the course template (`templates/dds-template.en.Rmd`; copy it into your repo). The data is the `cve.nist` table of the `mitre` package, branch `dds-2026` (version `1.0.0.9100`; **not** the CRAN one). Installation and check: the installation guide in [`01-S1`](../../01-S1/guia-instalacio.en.md).

Check this before anything else:

```r
packageVersion("mitre")   # 1.0.0.9100
nrow(mitre::cve.nist)     # 210804
```

If you get `1.0.0` or a table with 25 rows, you have the CRAN package: uninstall it and follow the guide.

To look up R Markdown syntax (YAML header, chunks, options), use the [Posit cheatsheet](https://opensource.posit.co/resources/cheatsheets/rmarkdown/rmarkdown.pdf).

## 1a — Knit the template and make it yours

The template already contains a minimal report that works: a histogram of the CVSS v3 score, a summary table and three limitations. You do not have to write it from scratch; you have to **knit it, understand it and modify it**.

1. Copy the template into your repo, put your name in `params$equip` and **Knit** without touching anything else. It has to work as it is.
2. Change the histogram bin width (`binwidth`) and knit again. Keep the one that shows the shape best and say why in one sentence.
3. The `mitre` README makes the same chart with a single line, `hist(mitre::cve.nist$cvss3.score)`. Try it in the console: what does it do with the CVEs that have no v3 score, and where does it say so?
4. Write **two sentences** interpreting the shape of the distribution. The figures you quote (how many CVEs are in the chart, how many were excluded) have to come from **inline code** (`` `r ...` ``), not from having copied them by hand.

> Hint: not every CVE has a v3 score. The template excludes them with a `filter()`; your text has to say how many they are.

## 1b — Extension: CVEs per year and most frequent CWEs

1. **CVEs per year of publication.** Get the year from `published.date` with `lubridate::year()`, **setting the time zone to UTC first** (`lubridate::with_tz(published.date, "UTC")`), and count how many CVEs there are each year. You already did this in exercise 0 with `table()`; now it has to end up in a chart and in a table inside the report. Without fixing the zone, the year of about a hundred CVEs depends on the computer that knits, and your result would not be the same as that of someone in another time zone.
2. **Top 10 CWE.** The `problem.type` column is a text string in JSON format, for example `["CWE-20","CWE-400","CWE-502"]`. Extract the identifiers with `stringr::str_extract_all(cve.nist$problem.type, "CWE-\\d+")`, keep them in a single vector and count them with `table()`. Show the ten most frequent in a table with `knitr::kable()`, with the name of each CWE. The name is in `mitre::cwe.weaknesses`; linking two tables (a *join*) is S3 material, which is why the line is already written for you here (`taula` is the result of `table()` sorted from most to least):

   ```r
   top10 <- tibble(cwe = names(taula)[1:10], mencions = as.integer(taula[1:10])) |>
     left_join(mitre::cwe.weaknesses |> transmute(cwe = paste0("CWE-", ID), nom = Name), by = "cwe")
   ```

   (`taula`, `mencions` and `nom` are Catalan words for “table”, “mentions” and “name”: they are only names, and the code is the same in the three languages.)

3. **The case.** Look up in `cve.nist` the two CVEs of the course case (`CVE-2021-44228` and `CVE-2017-5645`) and show their `cve.id`, `problem.type` and v3 score in a table.
4. **Limitations.** Write three points about what this report does **not** tell you (see the questions below).

## Questions you have to answer in the text

- How many CVEs do you have in total, how many have a v3 score and how many have at least one CWE? (Three figures, all with inline code.)
- 2025 has fewer CVEs than 2024. Does that mean there are fewer vulnerabilities? What does `max(published.date)` say?
- Look at the years before 2017. Do you think the figure describes reality or the *sample*? How could you check?
- The CWEs you have counted: are they CWEs per **CVE** or per **mention**? What difference does it make?

## The four rules, applied

Before submitting, check that your report meets them:

| Rule | Check |
|---|---|
| Portable project | No absolute path (`C:\...`); no `setwd()`. |
| No manual data manipulation | No number copied from the console into the text; no Excel in the middle. |
| Results connected to the text | Every figure in the text is inline code. |
| Version control | `git log` shows the `.Rmd` and the `.html` in a `commit`. |

## How it is validated

1. Close RStudio, open it again, **Knit**. If it fails or the result changes, it is not reproducible.
2. Somebody else (the lecturer, a classmate) has to be able to do the same with your repo and get the same HTML except for the date.
3. The *Provenance* section (`sessionInfo()`) has to state the `mitre` version.

## Criteria

| Criterion | Weight |
|---|---|
| Knits without errors from a fresh session | 30 % |
| Chart and table of CVEs per year and table of the top 10 CWE, correct (the chart and table the template already has do not count) | 25 % |
| Figures in the text connected to the code | 20 % |
| Honest interpretation and limitations | 15 % |
| Versioned in git, no absolute paths | 10 % |

## Submission and assessment

- **Deadline:** Wednesday 02/12/2026, 23:59.
- **How:** follow “Com es lliura cada exercici” in the README of the student repository (the README is in Catalan; in short: private repo, the lecturer as a collaborator, and the link to the *commit* sent as a campus message (My_Tech_Space > Missatges) with the subject `[DDS] S2-E1 Name Surname`).
- **Assessment:** this exercise is 20 % of **Practical 1**, which is worth 20 % of the course. Practical 1 is made up of exercise 1 (S2, 20 %), exercise 2 (S3, 30 %), exercise 3 (S4, 20 %) and the bridge exercise (30 %).
