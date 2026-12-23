"""Replay synthetic webhook deliveries with Python 3.10+."""

from dataclasses import dataclass



@dataclass(frozen=True)
class Event:
    event_id: str
    invoice_cop: int | None
    crm_cop: int | None


def route(event: Event) -> str:
    amounts = (event.invoice_cop, event.crm_cop)
    if any(type(amount) is not int or not 0 < amount <= 2**63 - 1
           for amount in amounts if amount is not None):
        raise ValueError("Expected positive whole COP amounts or None")
    if None in amounts:
        return "MISSING"
    return "MATCH" if event.invoice_cop == event.crm_cop else "REVIEW"


def receive(seen: dict[str, Event], event: Event) -> str:
    """Compare a delivery to the first message received with this ID."""
    if not isinstance(event.event_id, str) or not event.event_id.strip():
        raise ValueError("Missing event ID")
    result = route(event)
    if event.event_id in seen:
        return "DUPLICATE" if seen[event.event_id] == event else "CONFLICT"
    seen[event.event_id] = event
    return result


SAMPLE = (
    Event("W-41", 72_000_000, 72_000_000),
    Event("W-42", 83_910_000, 83_190_000),
    Event("W-42", 83_910_000, 83_190_000),
    Event("W-43", None, 68_000_000),
    Event("W-41", 71_000_000, 72_000_000),
)


def replay(events=SAMPLE):
    seen = {}
    for event in events:
        print(f"{event.event_id:<8} {receive(seen, event)}")
    print(f"Stored events: {len(seen)}")


if __name__ == "__main__":
    replay()
