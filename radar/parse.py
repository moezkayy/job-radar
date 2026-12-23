import email
import email.policy
import sqlite3
from pathlib import Path

conn = sqlite3.connect('radar.db')
with open("sql/002_jobs.sql", "r") as sql_table:
    sql_table_script = sql_table.read()
conn.executescript(sql_table_script)

for row in conn.execute("SELECT id, raw FROM raw_emails"):
    email_id = row[0]
    raw = row[1]
    msg = email.message_from_string(raw, policy=email.policy.default)
    body = msg.get_body(preferencelist=('plain',)).get_content()
    pieces = body.split("---------------------------------------------------------")
    for piece in pieces:
        split_line = piece.splitlines()
        cleaned_lines = []
        for line in split_line:
            clean_line = line.strip()
            if clean_line:
                cleaned_lines.append(clean_line)

        last_line = cleaned_lines[-1]
        extra_removed_list=[]
        if last_line.startswith("View job"):
            for item in cleaned_lines:
                if item not in ["This company is actively hiring", "Apply with resume & profile"] and "school alum" not in item:                    extra_removed_list.append(item)
            print(len(extra_removed_list))
            print(extra_removed_list)
            location = extra_removed_list[-2]
            company = extra_removed_list[-3]
            title = extra_removed_list[-4]
            links = extra_removed_list[-1]
            links_split = links.split("/")
            job_id = links_split[-2]
            url_raw = links.split("View job:")
            url = url_raw[1].strip()
            jobs_script = ("INSERT OR IGNORE INTO jobs ( job_id, title, company, location, url ) VALUES ( ?,?,?,?,? )")
            jobs_sql_values = ( job_id, title, company, location, url)
            conn.execute(jobs_script, jobs_sql_values)
            jobs_sight_script = ("INSERT OR IGNORE INTO job_sightings ( job_id, email_id) VALUES ( ?,? )")
            job_sight_values=(job_id, email_id)
            conn.execute(jobs_sight_script, job_sight_values)

conn.commit()

            
            
                        
                        
            


