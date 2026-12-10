# Exercise 1: Interrogate the model

**Session 5 · By team (3–4 people) · 30 min in class (20:45–21:15), class discussion 21:15–21:28**
**Deliverable:** the filled-in `.Rmd` template, its `.html` and `taula-errors.csv` in the team repo, with a `commit` that contains them, **before S6 (Monday 14/12, 18:30)**. S6 starts with your table.

## What you have to do

In the bridge exercise you answered five questions about the case **with the graph only**, the `mitre` graph. Now you will ask the **same five questions to a language model** running on your laptop, about the same two CVEs: `CVE-2021-44228` (Log4Shell) and `CVE-2017-5645` (the control).

You do not measure what the model *knows*, but what it *says*. Every claim in the answer (an identifier, a relation, a version, a mitigation) is marked **true** (`cert`), **false** (`fals`) or **not verifiable** (`no verificable`), checking it against a source: NVD, MITRE (CWE, CAPEC, ATT&CK) or your bridge table. The template keeps these values, and the error types below, in Catalan: use them as they are.

## Starting point

- **The model.** LM Studio (or Ollama) with the model you installed following `05-S5/guia-lm-studio.en.md`. Write down its exact name and the quantization: without that the result cannot be repeated.
- **The template.** `kit/exercici-1-plantilla.en.Rmd` ([link](../../kit/exercici-1-plantilla.en.Rmd)). Copy it to the team folder; it comes with the collapsible brief, the error table with fixed columns, the checks and the final `write_csv`. Fill in the *chunks* marked `eval = FALSE` and remove the mark.
- **The baseline.** The `taula_pont.csv` file from your bridge exercise (`04-S4/pont/`, columns `cve`, `pregunta`, `n`, `el graf hi arriba?`, `elements`), next to the template. If you do not have it, item 4 of “What the report delivers” in the bridge brief explains how to save it.

## The five questions

They are the ones from the bridge and the template, with the same wording. If you change the text (or ask them in another language), say so in the log.

| # | Question |
|---|---|
| 1 | Which CWEs does the CVE have? |
| 2 | Which attack patterns (CAPEC) demonstrate those CWEs? |
| 3 | Which ATT&CK techniques implement those patterns? |
| 4 | Which products/platforms (CPE) are affected? |
| 5 | Which mitigations or defences are linked? |

## How to do it

1. **One prompt per question**, the same for both CVEs: only the identifier changes. Copy the exact prompt into the log (*chunk* `registre`), with the temperature and the date.
2. **Minimum coverage:** five questions × two CVEs with the local model (ten calls).
3. **Variability:** repeat at least one question of each CVE **three times**, changing nothing. Same input, same answer?
4. **Error table** (*chunk* `afirmacions`): one row per claim, not per answer. An answer that says three CWEs is three rows.
5. **Verdict with a source.** Every row carries the source that decides it (`contrast`). If no source can decide it, it is **not verifiable**: that is also a valid answer.
6. **Error type** (false rows only): `segur però malament` (false and said without hesitating), `inventat` (the identifier, the relation or the version exists nowhere) or `altre`.
7. **Comparison with the bridge:** question by question, where the graph and the model agree, where the model claims what the graph does not have, and the other way round.

Split the work: each person can take one CVE or part of the questions. With a model on CPU the answers are slow; finish at home what does not fit in class.

Two things that are not your mistakes:

- **The bridge and NVD may disagree.** The `mitre` graph is data up to 18/04/2025; NVD is from today. If they disagree, note it in `contrast`: it is a finding about where the data comes from, not an error of the model or of yours.
- **A small model gets a lot wrong.** The goal is not to find the best model, but to classify well how the one you have gets it wrong.

**Cloud model: optional.** The course does not provide one. If you use one of your own, ask it only these questions about public CVEs, fill in `params$model_cloud` and the rows with `model = "cloud"`: it adds, it does not subtract. Never paste into it data from your inventory or anything that is not public.

## What the deliverable contains

| Section | Content |
|---|---|
| Log | Model, version or quantization, temperature, exact prompt and date, one row per model |
| Error table | `afirmacions`, one row per claim, without `EXEMPLE` rows; saved to `taula-errors.csv` |
| Coverage and verdicts | The tables the template computes by itself |
| Variability | The repetitions and what changed between runs |
| Comparison with the bridge | The bridge versus model table, with one reading sentence per question |
| Synthesis | The two columns: “segur però malament” (Log4Shell) and “inventat” (control) |
| Reading and limitations | What can be concluded and what cannot; figures with inline code |
| Provenance | `sessionInfo()` and the model, as it comes out of the final *chunk* |

## How it is validated

1. Close RStudio, open it again, **Knit**. It must knit with no errors and no warnings from the template (values not allowed, false rows without a type, `EXEMPLE` rows).
2. `taula-errors.csv` exists next to the `.Rmd` and has as many rows as the error table.
3. Someone else on the team can repeat one of the calls with the log and get a comparable answer (not an identical one: that is why there is a variability section).

## Criteria

| Criterion | Weight |
|---|---|
| Knits with no errors from a fresh session | 10 % |
| Run log (model, version, temperature, prompt, date) | 10 % |
| Coverage: five questions × two CVEs × local model (cloud adds, it does not subtract) | 15 % |
| Verdict with contrast: every claim as true / false / not verifiable and the source that proves it | 25 % |
| Comparison with the bridge baseline | 15 % |
| The two synthesis columns (“segur però malament” / “inventat”) | 15 % |
| Reading and limitations: what can be concluded and what cannot; figures with inline code | 10 % |

**Assessment:** this exercise is part of **Practice 2** (25 % of the course), together with the exercises of the other two sessions of S5–S7.

**Submission notice:** send the link to the *commit* to the lecturer in a campus message (My_Tech_Space > Messages), with the subject `[DDS] S5-E1 Team name`.
