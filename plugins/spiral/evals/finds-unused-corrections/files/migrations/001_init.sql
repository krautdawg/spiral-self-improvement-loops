CREATE TABLE tickets (id INTEGER PRIMARY KEY, body TEXT NOT NULL, queue TEXT);

CREATE TABLE ticket_corrections (
  id INTEGER PRIMARY KEY,
  ticket_id INTEGER NOT NULL REFERENCES tickets(id),
  predicted_queue TEXT NOT NULL,
  corrected_queue TEXT NOT NULL,
  agent_id INTEGER NOT NULL,
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
