# Exercise 2 (S6): Reverse engineering a real system

**By team (3–4 people) · S6, Monday 14/12 · 45 min in class (20:25–21:10): blind design 25 min, contrast 20 min**
**Deliverable:** this file filled in, plus the diagram (exported Excalidraw, Mermaid or a photo of the paper), in the team repo, with a `commit`, **at the end of S6 (21:25)**. S7 is the next day and reuses it in class, not at home.

## What you have to do

**Phase 1: Blind design (25 min).** Without looking at anything else. Brief: *given the raw title of a program from your inventory (the one you built earlier in the course), return the right CPE; if it does not exist, propose one.* Draw the architecture of the system that would solve it (in phase 2 we will compare it with a real open-source system): components, flows, **where the model takes part and where it does not**, and the control points. Free choice of tool: Excalidraw, Mermaid or photographed paper; you have to name the components yourselves.

**Phase 2: Contrast (20 min).** In class the architecture of a real open-source system that solves this problem is revealed; we give you its name and links then. Compare it with your diagram and fill in the differences table and then the component / risk / control one **about the real system**.

Limit: in class, only the open-source layer of the real system. Nothing about business, customers or real inventories.

## What the report delivers

1. Your **own diagram** (phase 1), not touched up after the contrast.
2. The **differences table** (phase 2).
3. The **component / risk / control** table about the real system, with **at least six rows**.

## Criteria

| Criterion | Weight |
|---|---|
| Own diagram: named components, where the model takes part and where it does not, control points; made before the contrast and not touched up | 25 % |
| Differences table: every difference classified and with the reason the real system does it that way | 25 % |
| Component / risk / control table: ≥ 6 rows about the real system, every risk concrete and every control verifiable | 30 % |
| Honesty: differences where your design was better or just as good, and what you did not understand | 10 % |
| Reusable in S7: readable without the team in front of you | 10 % |

Part of **Practice 2** (25 % of the course), together with the S5 and S7 exercises.

---

## Team

**Team:** … · **Members:** … · **Date:** …

## 1. Own diagram (phase 1)

*Link or file name of the diagram (`diagrama-equip.png`, `.svg`, `.excalidraw`, or the Mermaid block below). Write in one line what each flow does.*

```mermaid
flowchart LR
  E[Raw title] --> X[…]
  X --> S[CPE or proposal]
```

## 2. Differences table (phase 2)

*One row per difference between your diagram and the real system. Fill in only the columns that apply to each row: **I put** (you had it and the real system does too), **Not needed** (you had it and the real system does not), **I am missing** (the real system has it and you do not). The last column is the one that matters: why the real system does it that way.*

| # | I put | Not needed | I am missing | Why the real system does it that way |
|---|---|---|---|---|
| 1 | *…* | | | *…* |
| 2 | | *…* | | *…* |
| 3 | | | *…* | *…* |

*(Add rows. Delete the example marks from each row: they only show which column gets filled in.)*

## 3. Component / risk / control (about the real system)

*One component of the real system per row (≥ 6), not from your diagram. **Where it comes from** gives the source of the component (own code, public source, model, person…): this column is the parts inventory of the system. The **risk** is concrete (what can go wrong in this component), and the **control** is a measure that can be checked (not “review it”).*

| # | Component | Where it comes from | Risk | Control |
|---|---|---|---|---|
| 1 | *…* | *…* | *…* | *…* |
| 2 | *…* | *…* | *…* | *…* |
| 3 | *…* | *…* | *…* | *…* |
| 4 | *…* | *…* | *…* | *…* |
| 5 | *…* | *…* | *…* | *…* |
| 6 | *…* | *…* | *…* | *…* |

*Example format, for a component that is not from the real system (delete this row): Query log · own code · the log stores the user's personal data · limited retention and pseudonymisation of the identifiers.*

## 4. What you take to S7

*Two or three lines: the most serious risk you found and the control you would like to see in the graph (S7). S7 contrasts the table with the real controls of `kgcs-server`.*

- *…*
