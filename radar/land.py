# Build day 1: land the alert emails in SQLite
# You type the code. Start with Step 2 in the task panel.
import email
import email.policy
import sqlite3
from pathlib import Path

conn = sqlite3.connect('radar.db')
with open("sql/001_raw_emails.sql", "r") as sql_table:
    sql_table_script = sql_table.read()
conn.executescript(sql_table_script)

for file in sorted(Path('fixtures').glob('*.eml')):
    with open(file, "rb") as f:
        data = f.read()
    msg = email.message_from_bytes(data, policy=email.policy.default)
    sql_script = "INSERT OR IGNORE INTO raw_emails (message_id, received_at, header_from, subject, raw) VALUES (?,?,?,?,?)"
    values = (msg["Message-ID"],msg["Date"],msg["From"],msg["Subject"],data.decode())
    conn.execute(sql_script, values)
conn.commit()
print(conn.execute("SELECT COUNT(*) FROM raw_emails").fetchone()[0])
