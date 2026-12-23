CREATE TABLE IF NOT EXISTS llm_scores (
    job_id TEXT,
    model TEXT,
    label TEXT,
    seconds REAL,
    PRIMARY KEY (job_id, model)
);-- Build day 4: your llm_scores table
