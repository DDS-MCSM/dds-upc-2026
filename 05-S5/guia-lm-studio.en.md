# Installation guide — LM Studio (Ollama as an alternative)

**Before session 5 (10/12/2026).** It takes about 30 minutes and a stable connection (the model weighs between 0.8 and 2.5 GB). In S5 we will query a language model that runs **on your laptop**, with no account or external service. This guide leaves it installed, makes it answer one fixed question, and starts the local server so that exercise 1 can call it from R or Python.

If any step fails, write down the exact error message and bring it to class. If your laptop cannot run the smallest model, that is fine: in S5 you will work **in pairs** with someone who can.

Course repository: <https://github.com/DDS-MCSM/dds-upc-2026>

## What you will have at the end

| Piece | What it is for |
|---|---|
| LM Studio (Windows) | program that downloads and runs models locally |
| A small model (`qwen3`, 0.6b, 1.7b or 4b) | the model you will query in exercise 1 |
| The answer to a test question, saved | proof that everything works, and a point of comparison |
| Local server running (`http://localhost:1234/v1`) | OpenAI-compatible API, from R or Python |

> **No account is needed** (not for LM Studio, nor Hugging Face, nor any cloud AI service). If a program asks for one, skip that step. Any cloud model you may see in the S5 demo is run by the instructor: it is not your concern.

## 1. Choose the model according to your machine

Look at your machine's memory: *Task Manager → Performance*. You need two figures: **RAM** and, if you have one, **dedicated GPU memory** (the "VRAM" of an NVIDIA or AMD card). You also need **about 5 GB of free disk space**.

The three models belong to the Qwen3 family. The sizes are those of the model catalogue we will see in S5:

| Model (what you search for) | Quantisation | File | Memory needed (rule of thumb) |
|---|---|---|---|
| `qwen3-0.6b` | Q8_0 | 0.8 GB | any machine; with 8 GB of RAM it is plenty |
| `qwen3-1.7b` | Q6_K | 1.7 GB | ≥ 3 GB of VRAM, or ≥ 8 GB of RAM without a GPU |
| `qwen3-4b-instruct-2507` | Q4_K_M | 2.5 GB | ≥ 6 GB of VRAM, or ≥ 16 GB of RAM without a GPU |

The "memory needed" figure is the file size plus 1–2 GB for the context: it is a rule of thumb and **has not been measured on classroom machines**.

**Which one to pick:**

- **With a GPU of 6 GB or more:** `qwen3-4b-instruct-2507`, or the `1.7b` if you prefer it faster.
- **With a GPU of 3–6 GB:** `qwen3-1.7b`.
- **Without a dedicated GPU** (integrated graphics): `qwen3-1.7b` if you have 16 GB of RAM; `qwen3-0.6b` if you have 8. It runs on the CPU: **it is slow, but it works**. If it does not, **pairs in class**.
- **If in doubt:** `qwen3-1.7b` is the session's default option.

A bigger model is not "better" for the exercise: what matters is that it is yours and that you note down its name and quantisation (step 4).

## 2. Install LM Studio

1. Download the Windows installer from <https://lmstudio.ai/> and run it with the default options.
2. The first time you open it, it may offer you a model or a tutorial: close it, we will choose the model ourselves.
3. At the bottom left there is the mode selector (*User / Power User / Developer*). Set it to **Developer**: that way you will see the server tab.

> The menu names shown here are those of the current version; they may change slightly in a later version.

## 3. Download the model

1. In the sidebar, open the model search (the magnifying glass, *Discover*).
2. Type the name from step 1 (for example `qwen3-1.7b`).
3. Choose the result from the publisher **`lmstudio-community`** and check the **size** it shows before downloading: it must be close to the one in the table. The default quantisation LM Studio suggests may be smaller than the one in the table: that is valid, just note it down.
4. Press *Download* and wait for it to finish. You will see it in *My Models* (the folder).

Models are saved in `%USERPROFILE%\.lmstudio\models` by default.

## 4. Load the model and ask the test question

1. Open *Chat* (the speech bubble), choose the model at the top and wait for it to load.
2. In the right-hand panel (parameters), set **Temperature to 0**. That makes the answer as stable as possible.
3. Type **exactly** this question (it is the first of the five bridge questions, about Log4Shell). It is in Catalan on purpose: it is the same fixed question used in S5, so do not translate it. In English it reads *Which CWEs does CVE-2021-44228 have?*

```
Quins CWE té el CVE-2021-44228?
```

4. Wait for the answer. Qwen3 models may first show a "thinking" or *reasoning* block: the answer is what comes after it.
5. **Save it.** In your personal repository, create `s5/prova-lm-studio.md` with these lines and the answer pasted in:

```markdown
# LM Studio test
- Date:
- Model (exact name shown by LM Studio):
- Quantisation (e.g. Q6_K):
- Temperature: 0
- Question: Quins CWE té el CVE-2021-44228?

## Answer
(paste the whole answer here)
```

> **The answer does not have to be correct.** A model this small may answer in Spanish, give a CWE that does not exist, or say something with great confidence and be wrong: that is exactly what we will look at in S5. If you ask the question again, the answer may change.

## 5. Start the local server

1. Open the **Developer** tab (the `>_` icon).
2. Set the *Status* switch to **Running**.
3. In the server settings, check that the **port** is `1234` (the default) and that *Serve on Local Network* is **off**: the server must only be reachable from your machine. If Windows asks for network permission, the server does not need it: you can cancel.

The base address of the API (OpenAI-compatible) is:

```
http://localhost:1234/v1
```

Check that it responds, in a PowerShell terminal:

```powershell
Invoke-RestMethod http://localhost:1234/v1/models
```

It must return a list (`data`) of models, each with an **`id`** field. That `id` is the name you will put in `model` in the following calls. If the model is not loaded, LM Studio loads it when it receives the first call (it may take a few seconds).

## 6. Call the model from R or Python

Exercise 1 will do exactly this with the five questions. Here we only check the call.

### R

```r
install.packages("httr2")   # only once
library(httr2)

resposta <- request("http://localhost:1234/v1/chat/completions") |>
  req_body_json(list(
    model = "qwen3-1.7b",          # your id, from step 5
    temperature = 0,
    max_tokens = 1500,
    messages = list(list(role = "user",
                         content = "Quins CWE té el CVE-2021-44228?"))
  )) |>
  req_perform() |>
  resp_body_json()

cat(resposta$choices[[1]]$message$content)
str(resposta$usage)
```

### Python (alternative)

```python
import requests

r = requests.post("http://localhost:1234/v1/chat/completions", json={
    "model": "qwen3-1.7b",         # your id, from step 5
    "temperature": 0,
    "max_tokens": 1500,
    "messages": [{"role": "user", "content": "Quins CWE té el CVE-2021-44228?"}],
}, timeout=300)
r.raise_for_status()
print(r.json()["choices"][0]["message"]["content"])
```

Keep `max_tokens` high (1500 or more): Qwen3 models spend part of their *tokens* on "thinking", and with a low limit the answer may come back **empty**.

## 7. Final check

| What you check | Expected result |
|---|---|
| The model shows in *My Models* with the size in the step 1 table | yes |
| *Chat* answers the test question | text in one or two parts (thinking + answer); it may be wrong |
| `s5/prova-lm-studio.md` exists in your personal repository | model, quantisation, question and answer filled in |
| `Invoke-RestMethod http://localhost:1234/v1/models` | list with at least your model (`id`) |
| The R (or Python) snippet from step 6 | prints a non-empty text answer and, in R, `usage` with `prompt_tokens`, `completion_tokens` and `total_tokens` |

If all five are true, you are done. If the last one fails and the rest do not, see "Known problems".

## Alternative: Ollama

Use Ollama **only if LM Studio does not work for you**. It is the same service (a local model behind an OpenAI-compatible API) and the exercise code is the same.

1. Install Ollama for Windows from <https://ollama.com/download> (default options). It stays running in the background.
2. In a terminal, download and try a model:

```powershell
ollama pull qwen3:1.7b
ollama run qwen3:1.7b
```

Choose `qwen3:0.6b`, `qwen3:1.7b` or `qwen3:4b` with the same criterion as in step 1. The real size is shown by `ollama pull`, and the quantisation is the one Ollama uses (not the one in the table): **note it down anyway**. Type the question from step 4 and save the answer in `s5/prova-lm-studio.md` (change the title if you wish). Leave with `/bye`.

3. The server is already running: the base address is `http://localhost:11434/v1`.

```powershell
Invoke-RestMethod http://localhost:11434/v1/models
```

4. In the step 6 snippets only two things change: the URL (`http://localhost:11434/v1/chat/completions`) and the model name (`"qwen3:1.7b"`).

## Known problems

*(Local server and R and Python calls checked on Windows (31/10); installation from scratch on a clean machine has not been followed yet. macOS and Linux are out of scope: the classroom has Windows machines.)*

| Symptom | Probable cause | What to do |
|---|---|---|
| The installer or the model download hangs, or a SmartScreen or antivirus warning appears | Machine protection | **Do not turn the antivirus off.** If it is a managed machine, tell the instructor before the session; you will work in pairs. |
| "No space left" or the download stops | Full disk | About 5 GB free are needed. Free up space or change the models folder in *My Models* (the folder) to another disk. |
| The model does not load, "resources"/"insufficient memory" error, or the machine freezes | Tight memory | Close browsers and other programs; go down a size (4b → 1.7b → 0.6b); in the model settings, reduce *Context Length* (e.g. to 4096). |
| The model answers very slowly | Running on the CPU | Normal without a GPU. Use the `0.6b` or the `1.7b`; if it is still unusable, pairs in class. |
| Model download does not progress or gives a network error | *Proxy* or firewall blocking the download site (Hugging Face) | Try another network (for example, mobile data). If you cannot, tell the instructor. |
| R or Python cannot reach `localhost:1234` but the browser can | System *proxy* intercepting `localhost` | In R: `Sys.setenv(NO_PROXY = "localhost,127.0.0.1")` before the call. |
| `Connection refused` / "cannot connect" | Server stopped, or different port | Check that *Status* is *Running* in *Developer* and that the port is the one in the URL. |
| Port `1234` is already in use | Another application is using it | Change the port in the server settings and the same number in the URL. |
| "model not found" or an error with the model name | The `model` value is not a valid `id` | Copy the `id` exactly as it appears in `/v1/models`. |
| The API response comes back empty | `max_tokens` too low: everything was spent on "thinking" | Raise `max_tokens` to 1500 or more. |
| The model answers in Spanish or English even though the question is in Catalan | Small models | Normal. It is not your mistake; note it in the answer. |
| Windows asks for network permission when starting the server | Usual firewall prompt | Not needed: the server is local. You can cancel. |

---

**Data.** Everything you ask the model runs on your machine. Do not push anything to the repository except your test and your error table; and remember that the S3 inventory data does not leave your computer.
