-- Step 3: write your raw_emails table here
CREATE TABLE IF NOT EXISTS raw_emails
(id INTEGER PRIMARY KEY , message_id  TEXT NOT NULL UNIQUE,
received_at TEXT, header_from TEXT, subject TEXT, raw TEXT,
processed_at)