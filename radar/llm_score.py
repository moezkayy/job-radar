# Build day 4: let an AI model score the jobs
import json
import sqlite3
import time
import urllib.request

raw_prompt = """ I am a Data Engineer with 2 years of professional experience. Based solely on the job title, assess whether I should apply.

- yes = Good chance. Reasonable fit for my experience.
- maybe = Stretch role. A gamble, but worth considering.
- no = Extremely unlikely. Requires significantly more experience or seniority.

Be realistic, not overly optimistic.

Respond with exactly one lowercase word: yes, maybe, or no.

Job title: {role} """

labels = ["yes","no","maybe"]

conn = sqlite3.connect("radar.db")
ai_model = "qwen3.5:9b"
ollama_address = "http://localhost:11434/api/chat"
with open("sql/004_llm_scores.sql", "r") as sql_table:
    conn.executescript(sql_table.read())

for row in conn.execute("SELECT job_id, title FROM jobs"):
    job_id = row[0]
    title = row[1]
    prompt = raw_prompt.replace("{role}", title)
    prompt_request = {"model": ai_model, "messages": [{"role": "user", "content": prompt}], "stream": False, "think": False,"options": {"temperature": 0}}
    prompt_json_byte = json.dumps(prompt_request).encode()
    envelope = urllib.request.Request(ollama_address, data=prompt_json_byte, headers={"Content-Type": "application/json"})
    start_time = time.time()
    response = urllib.request.urlopen(envelope)
    reply = json.load(response)
    end_time = time.time()
    time_dif = end_time - start_time
    time_dif_mili = round((time_dif * 1000),2)
    raw_b = reply["message"]["content"]
    normalize_b = raw_b.lower().strip().strip(".")
    if normalize_b in labels:
        print(normalize_b + " " + job_id+ " " + title)
        print(f"the time it toke was {time_dif_mili} miliseconds")
        conn.execute("INSERT OR REPLACE INTO llm_scores (job_id, model, label, seconds) VALUES (?,?,?,?)",
                 (job_id, ai_model, normalize_b, time_dif))
    else:
        print("invalid"+ " " + job_id+ " " + title)
        print(f"the time it toke was {time_dif_mili} miliseconds")
        conn.execute("INSERT OR REPLACE INTO llm_scores (job_id, model, label, seconds) VALUES (?,?,?,?)",
                 (job_id, ai_model, "invalid", time_dif))

conn.commit()