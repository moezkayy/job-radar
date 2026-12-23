CREATE TABLE IF NOT EXISTS job_sightings
 ( job_id TEXT, email_id INTEGER, PRIMARY KEY (job_id,email_id));
CREATE TABLE IF NOT EXISTS jobs (
    job_id TEXT PRIMARY KEY,
    title TEXT,
    company TEXT,
    location TEXT,
    url TEXT
);

 