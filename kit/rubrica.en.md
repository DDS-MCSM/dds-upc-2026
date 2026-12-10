# Rubric: six criteria, 0–3

One single rubric for Part 2 (S5–S8). It is used on the hackathon deliverable (S8) and, with the criteria that apply, on exercises 1–3. Source: “Two levels, one rubric” in the S8 sheet.

**Scale per criterion:** 0 · 1 · 2 · 3. The descriptors for 0 and 3 are the ones in the sheet. 1 and 2 are intermediate points: **1** = the intention is visible but incomplete or generic; **2** = complete but with one specific gap (the feedback must say which). Maximum score: 18 (6 × 3).

**Two levels.** *Construir* (build): working prototype (R or Python, your choice). *Dissenyar* (design): full architecture + validation plan with four cases + risk and controls sheet, no code and with the same demand on reasoning. The rubric is the same; what changes is the evidence.

| # | Criterion | 0 | 3 | Evidence that shows it (section of `plantilla-lliurable.en.Rmd`) |
|---|---|---|---|---|
| 1 | **Bounded problem** | “a security assistant” | user, task, input, output, limits | §1: the five fields filled in with a concrete use case (who asks, what, with which input, what they receive, what is left out). *Construir and Dissenyar: the same.* |
| 2 | **Justified architecture** | catalogue of pieces | every piece answers a concrete limitation | §2: Mermaid diagram + “piece → limitation it solves” table (the limitations are the ones from the error table of exercise 1 and from the comparison of exercise 2). No piece without a limitation. |
| 3 | **Grounding and provenance** | the model answers alone | every claim carries identifier, source, graph version | §3 and §4: *Construir*: the example run shows, per claim, identifier + source + graph version (`BuildMetadata`). *Dissenyar*: the designed answer format carries these fields and says where each one comes from. |
| 4 | **Validation with negative cases** | only the success case | the 4 cases, with expected and actual result | §5: table with the four cases (success, incomplete data, ambiguous case, wrong answer). *Construir*: expected and **actual** (run). *Dissenyar*: expected and **how it would be measured**; the actual result is a prediction marked as such. |
| 5 | **Risks and controls** | generic | ≥ 3 risks of the system itself with control and owner | §6 (and the compliance sheet in §7): three or more risks of the team's system, not of “AI” in general, each with a concrete control and a responsible person or role. |
| 6 | **Honest limitations** | none | what it does not do, where it fails, what would be needed | §8: what the system does not do, where it fails (with a case from §5 or from exercise 1 that shows it) and what would be needed to fix it. |

## Where each criterion is worked on in S5–S8

Indicative; the exercises are not assessed with all six criteria, only with those that apply.

| Session | Exercise | Criteria it covers |
|---|---|---|
| S5 | 1: Interrogate the model | 4 (negative cases: the errors are hunted), 6 (limitations of the model) |
| S6 | 2: Reverse engineering a real system | 2 (justified architecture), 5 (risks and controls) |
| S7 | 3: With and without grounding | 3 (grounding and provenance), 6 (where the graph does not answer) |
| S8 | Hackathon | all six |

## How it is used

- **Feedback per team:** a copy of this table with the score from 0 to 3 per criterion and one evidence sentence (the section of the deliverable where it can be seen). The feedback sheet is built from it.
- **A criterion with no evidence in the section where it belongs is a 0**, even if the reasoning is in another section or was said in class.
- It can be part of a practical if the assessment allows it: the weight within the assessment will be announced in class. No weight between criteria is fixed here.
