# Exercise 2: cpe-ops on your own inventory

**Session 6 · Individual · 30 min in class (20:35–21:05), the rest at home**
**Deliverable:** `exercici-2.md` in your repo, with a `commit`. **Deadline: Sunday 20 December, 23:59.** Send the notice through the campus messenger, with the subject `[DDS] S6-E2 Name Surname` and the link to the commit.

## The problem

> Given the raw title of a program in your inventory, return the correct CPE.

You already know it: when you matched your inventory against the CPE dictionary, almost no vendor and product pair matched. Then you saw how a model on its own gets it wrong. Now you use a system that combines the dictionary, a local model and a validator: **the model proposes, the code validates**.

## Before you start

You need steps 1 to 4 of the [`cpe-ops-lab`](https://github.com/DDS-MCSM/cpe-ops-lab) README done: the tool installed (`cpeops --version` answers `cpeops 0.3.0`), the dictionary downloaded and LM Studio running its local server.

**Rule: the inventory does not leave your laptop.** It is a profile of your machine and of you. Everything the tool generates goes to the `out\` folder, which is not versioned. The deliverable holds counts and three chosen cases, never the list of titles or any file from `out\`.

## Steps

1. **Data folder and inventory.** From the `cpe-ops-lab` folder:

   ```powershell
   New-Item -ItemType Directory -Force out\meu\data
   Copy-Item -Recurse out\prova\data\cache out\meu\data\cache
   cpeops inventory --output out\meu\inventari.csv
   ```

   Note how many titles it found.

2. **L0 over the whole inventory** (dictionary only, no call to the model):

   ```powershell
   cpeops --data out\meu batch --input out\meu\inventari.csv --origin meu --stage l0 --identity <your-name>
   ```

   Note how many titles end in each state (the last line of the output says so).

3. **L2 over 20 titles** (with the model):

   ```powershell
   cpeops --data out\meu batch --input out\meu\inventari.csv --origin meu --stage l2 --identity <your-name> --limit 20
   ```

   Note the states (`RESOLVED`, `UNVERIFIED`, `UNRESOLVED`), the model you used and how long it took. On a laptop without a GPU it can take a while; if it is interrupted, run the same command again and it continues where it was.

4. **Look at the result** in the web portal (`cpeops --data out\meu web --identity <your-name>`, at `http://127.0.0.1:8766/today`; leave the stage selector on `l2`) or export it and open it with R or a spreadsheet:

   ```powershell
   cpeops --data out\meu export --results out\meu\results.csv
   ```

   It is normal for few titles to end up `RESOLVED`: in this edition search is turned off and the system only accepts what the dictionary confirms. An `UNVERIFIED` is not a tool error; it is a proposal that you have to judge.

5. **Verdict by hand for 10 of those 20 titles.** For each one decide: **correct**, **incorrect** or **not software** (a driver, an update, a language pack). Check it in the official NVD dictionary (<https://nvd.nist.gov/products/cpe/search>) and note only the count.

6. **Three commented cases**, with the title and what the tool returned: one it gets right, one where the proposal is wrong and one that is not software. Choose common programs (a browser, an editor) that do not identify your machine.

7. **One sentence:** what did the validator or the dictionary stop that the model on its own would have let through?

## What to hand in

A file `exercici-2.md` with:

| Section | Content |
|---|---|
| Environment | Model, and whether the laptop has a GPU |
| Counts | Titles in the inventory · states after L0 · states of the 20 titles after L2 · L2 time |
| Verdict | Of 10 titles: how many correct, incorrect and "not software" |
| Three cases | Title, the tool's result, your verdict and why |
| One sentence | What the system prevented |
| How I did it | What you used (AI included) and one thing that works and you do not understand yet |

## If something fails

| Symptom | What to do |
|---|---|
| `cpeops inventory` fails or returns zero titles | Plan B: from R, export the clean data frame of the inventory exercise with a single `title` column (for example `paste(vendor, product, version)`), with `write.csv(..., row.names = FALSE, fileEncoding = "UTF-8")`, inside `out\meu\`, and pass that file to `--input` |
| `batch: zero records processed` | The dictionary is missing in `out\meu\data\cache`. `cpeops --data out\meu jobs` confirms it |
| L2 fails or is very slow | LM Studio is not running its server, or the `model:` in `config\providers.yml` is not the one you have loaded |
| You cannot get it to work | Hand it in anyway: say how far you got, which error you see and what you tried. That counts too |

## How it is graded

| Criterion | Weight |
|---|---|
| The tool ran on your own inventory and the counts are there | 30 % |
| Verdict by hand for 10 titles, checked against the dictionary | 30 % |
| Three cases commented with judgement | 25 % |
| Privacy (no file from `out\`, no list of titles) and "How I did it" | 15 % |

You may use AI. What counts is that you understand what you hand in and that you checked what you claim.
