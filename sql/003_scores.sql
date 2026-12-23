-- Build day 3: your my_labels and rule_scores tables
CREATE TABLE IF NOT EXISTS my_labels (job_id TEXT PRIMARY KEY, label TEXT);
CREATE TABLE IF NOT EXISTS rule_scores( job_id TEXT PRIMARY KEY, label TEXT, reason TEXT);
