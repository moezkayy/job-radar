# Build day 3: score the jobs
import email
import email.policy
import sqlite3
from pathlib import Path

conn = sqlite3.connect('radar.db')
with open("sql/003_scores.sql", "r") as sql_table:
    sql_table_script = sql_table.read()
conn.executescript(sql_table_script)
yes_labels = ["data engineer","data analyst"]
no_labels = ["senior" , "executive", "head", "manager", "principal"]
maybe_labels = ["data architect"]

for row in conn.execute("SELECT job_id, title FROM jobs"):
    job_id = row[0]
    title = row[1]
    if any(label in title.lower() for label in no_labels):
        no_label_sql = ("INSERT OR REPLACE INTO rule_scores (job_id,label,reason) VALUES (?,?,?)")
        no_label_values = ( job_id, "no", "contains a bad keyword" )
        conn.execute(no_label_sql,no_label_values)
    elif any(label in title.lower() for label in yes_labels):
            yes_label_sql = ("INSERT OR REPLACE INTO rule_scores (job_id,label,reason) VALUES (?,?,?)")
            yes_label_values = ( job_id, "yes", "contains a good keyword" )
            conn.execute(yes_label_sql,yes_label_values)
    elif any(label in title.lower() for label in maybe_labels):
            maybe_label_sql = ("INSERT OR REPLACE INTO rule_scores (job_id,label,reason) VALUES (?,?,?)")
            maybe_label_values = ( job_id, "maybe", "contains a maybe keyword" )
            conn.execute(maybe_label_sql,maybe_label_values)
    else:
        default_label_sql = ("INSERT OR REPLACE INTO rule_scores (job_id,label,reason) VALUES (?,?,?)")
        default_label_values = ( job_id, "default", "contains no keyword" )
        conn.execute(default_label_sql,default_label_values)
conn.commit()
            
      
