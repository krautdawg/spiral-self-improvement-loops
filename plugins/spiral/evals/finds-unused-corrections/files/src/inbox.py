"""Actions of support agents in the inbox."""


def move_ticket(db, ticket_id, new_queue, agent_id):
    old = db.execute("SELECT queue FROM tickets WHERE id = ?", (ticket_id,)).fetchone()[0]
    db.execute("UPDATE tickets SET queue = ? WHERE id = ?", (new_queue, ticket_id))
    db.execute(
        "INSERT INTO ticket_corrections (ticket_id, predicted_queue, corrected_queue, agent_id) VALUES (?, ?, ?, ?)",
        (ticket_id, old, new_queue, agent_id),
    )
