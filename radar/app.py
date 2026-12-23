# Build day 5: show the jobs on a web page
import sqlite3
import streamlit as st
conn = sqlite3.connect("radar.db")


st.title("JOB RADAR")
total_correct_matches = conn.execute('SELECT COUNT(*) FROM my_labels JOIN llm_scores ON my_labels.job_id = llm_scores.job_id WHERE llm_scores.label = my_labels.label AND llm_scores.model = "qwen3.5:9b"').fetchone()[0]
total_jobs = conn.execute('SELECT COUNT(*) FROM my_labels').fetchone()[0]

ai_score = f"{total_correct_matches} out of {total_jobs}"

st.metric("ai_score",ai_score)
st.header("Yes Jobs")
for row in conn.execute("SELECT title, company, url FROM jobs JOIN llm_scores ON jobs.job_id = llm_scores.job_id WHERE llm_scores.label = 'yes' AND llm_scores.model = 'qwen3.5:9b'"):
    title = row[0]
    company = row[1]
    url = row[2]
    st.write(f"{title} at {company}")
    split_url = url.split("?")
    clean_url = split_url[0]
    st.link_button("Open", clean_url)
    
st.header("Maybe Jobs")
for row in conn.execute("SELECT title, company, url FROM jobs JOIN llm_scores ON jobs.job_id = llm_scores.job_id WHERE llm_scores.label = 'maybe' AND llm_scores.model = 'qwen3.5:9b'"):
    title = row[0]
    company = row[1]
    url = row[2]
    st.write(f"{title} at {company}")
    split_url = url.split("?")
    clean_url = split_url[0]
    st.link_button("Open", clean_url)
    

          
