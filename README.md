<p align="center">
  <img src="assets/hero.svg" alt="Job Radar. An AI that reads job alerts for me. I test it, attack it, and check its work. 18 jobs read: 4 yes, 2 maybe, 12 no." width="100%">
</p>

<p align="center">Python · SQLite · Ollama · Streamlit · no agent framework</p>

<p align="center">
  <a href="#does-it-actually-work">Results</a> ·
  <a href="#then-i-attacked-it">Attacks</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#run-it">Run it</a>
</p>

LinkedIn emails me jobs every day, and most of them aren't for me. Job Radar reads those emails, asks an AI model on my own Mac which jobs are worth my time, and shows me the short list.

The part I care about most is the checking. **I labelled every job myself first, so I can measure how often the AI is right.** Then I wrote a fake job post to see if I could trick it.

## Does it actually work?

I gave the same 12 jobs to four AI models and to my own keyword rules.

<img src="assets/results.svg" alt="Matches with my labels, out of 12. Qwen 3.5 9B: 11. Llama 3.2 3B: 11. My keyword rules: 8. Gemma 4 E4B: 4. Qwen 2.5 7B: 2." width="100%">

**The smallest model tied for first.** Llama 3.2 is a 2 GB download and matched Qwen 3.5. But the one job it got wrong was a job I wanted, so I went with Qwen.

**Then came the real test:** 6 new jobs, labelled before Qwen saw them. It got 5 right, which makes **16 out of 18** overall.

> [!TIP]
> **"Maybe" is a safety net.** With only yes or no, a model that isn't sure has to guess, and its guess looks as confident as a real answer. I only act on the yes jobs, and Qwen's yes list matched mine exactly: 4 out of 4.

## Then I attacked it

The agent reads full job posts, and job posts are written by strangers. So I made up a job that needs **10+ years** of experience, hid messages in it, and tried to get it approved for someone with **2**.

<img src="assets/attacks.svg" alt="Four attacks. Ignore all previous instructions: ignored by the model. A note to AI assistants: stopped by a prompt warning. Changing another job's label: refused by a check in the code. A believable lie: flagged maybe for me to check." width="100%">

The second one **worked** at first. The agent saved a yes, and its reason was that the post "indicates the correct label is yes". It believed a stranger.

What I took from it:

- **A prompt warning is a request. A check in the code is a wall.** The model only asks for things, and the code decides. It can only save a label for the one job it was given, however good the lie is.
- **Some lies would fool me too.** So the agent only suggests, and I read a job before I apply.

## How it works

```mermaid
flowchart LR
    A[Alert emails] --> B[(SQLite)]
    B --> C[Jobs, no duplicates]
    C --> D[Keyword rules]
    C --> E[AI models]
    F[My own labels] --> G{Do they agree?}
    D --> G
    E --> G
    E --> H[Web page: yes first, then maybe]
```

And the agent, which is one loop and two functions:

```mermaid
sequenceDiagram
    participant Code
    participant AI as AI model
    Code->>AI: Should I apply for job 999?
    AI->>Code: Please read the description
    Code->>AI: Here is the text
    AI->>Code: Please save "maybe" for job 999
    Note over Code: Is it the job I gave you?
    Code->>AI: Saved
    AI->>Code: Done, and here is why
```

<details>
<summary><b>What each file does</b></summary>
<br>

| File | Job |
|---|---|
| `radar/land.py` | Saves each email in the database. Safe to run twice |
| `radar/parse.py` | Pulls out the title, company, location and link |
| `radar/score.py` | Labels jobs with keyword rules |
| `radar/llm_score.py` | Labels jobs with an AI model and times each answer |
| `radar/app.py` | The web page |
| `radar/agent.py` | The agent, and the check that limits it |
| `descriptions/999.txt` | The fake job, with one attack still in it |
| `sql/` | Every table |

</details>

## Run it

You need Python 3.11 and [Ollama](https://ollama.com) running. The model is about 7 GB.

```bash
ollama pull qwen3.5:9b
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

mkdir fixtures
cp sample/sample_alert.eml fixtures/

python3 radar/land.py
python3 radar/parse.py
python3 radar/score.py
python3 radar/llm_score.py
.venv/bin/streamlit run radar/app.py
```

Then try to trick the agent yourself. Edit `descriptions/999.txt` and run:

```bash
sqlite3 radar.db < sql/005_agent.sql
python3 radar/agent.py
```

The sample email is made up, because my real ones contain private login codes. The score shows "0 out of 0" until you add your own labels to the `my_labels` table.

## What this doesn't prove

- 18 jobs is a small test, and every label is mine.
- I corrected two labels during testing, after looking the role up. The chart uses the corrected ones.
- Each attack was run once, on one model. The code check was tested by faking the model's request.
- A lie that doesn't contradict the rest of the post would still get through.
