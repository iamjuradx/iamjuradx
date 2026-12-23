"""Replay synthetic webhook deliveries with Python 3.10+ and SQLite."""

from dataclasses import dataclass
import sqlite3


@dataclass(frozen=True)
class Event:
    event_id: str
    invoice_cop: int | None
    crm_cop: int | None


def database() -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    db.execute("""
        CREATE TABLE events (
            event_id TEXT PRIMARY KEY,
            invoice_cop INTEGER,
            crm_cop INTEGER,
            route TEXT NOT NULL
        )
    """)
    return db


def route(event: Event) -> str:
    amounts = (event.invoice_cop, event.crm_cop)
    if any(type(amount) is not int or not 0 < amount <= 2**63 - 1
           for amount in amounts if amount is not None):
        raise ValueError("Expected positive whole COP amounts or None")
    if None in amounts:
        return "MISSING"
    return "MATCH" if event.invoice_cop == event.crm_cop else "REVIEW"


def receive(db: sqlite3.Connection, event: Event) -> str:
    """Keep the first payload. Surface conflicting retries without overwriting it."""
    if not isinstance(event.event_id, str) or not event.event_id.strip():
        raise ValueError("Missing event ID")
    result = route(event)
    payload = (event.invoice_cop, event.crm_cop)
    with db:
        inserted = db.execute(
            "INSERT INTO events VALUES (?, ?, ?, ?) ON CONFLICT(event_id) DO NOTHING",
            (event.event_id, *payload, result),
        )
        if inserted.rowcount:
            return result
        original = db.execute(
            "SELECT invoice_cop, crm_cop FROM events WHERE event_id = ?",
            (event.event_id,),
        ).fetchone()
        return "DUPLICATE" if payload == original else "CONFLICT"


SAMPLE = (
    Event("W-41", 72_000_000, 72_000_000),
    Event("W-42", 83_910_000, 83_190_000),
    Event("W-42", 83_910_000, 83_190_000),
    Event("W-43", None, 68_000_000),
    Event("W-41", 71_000_000, 72_000_000),
)


def replay(events=SAMPLE):
    db = database()
    try:
        for event in events:
            print(f"{event.event_id:<8} {receive(db, event)}")
        count = db.execute("SELECT COUNT(*) FROM events").fetchone()[0]
        print(f"Stored events: {count}")
    finally:
        db.close()


if __name__ == "__main__":
    replay()
