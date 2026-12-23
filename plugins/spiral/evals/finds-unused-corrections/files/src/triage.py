"""Pick a queue for a new support ticket."""

PROMPT = """Sort this support mail into one queue: billing, bug, account or other.
Answer with the queue name only.

{body}"""


def triage(db, llm, ticket):
    queue = llm.complete(PROMPT.format(body=ticket["body"])).strip().lower()
    if queue not in {"billing", "bug", "account", "other"}:
        queue = "other"
    db.execute("UPDATE tickets SET queue = ? WHERE id = ?", (queue, ticket["id"]))
    return queue
