import json
from pathlib import Path

from app.models import Event

DATA_DIR = Path(__file__).parent.parent / "data"

def load_events() -> list[Event]:
    raw = json.loads((DATA_DIR / "events.json").read_text(encoding="utf-8"))
    return [Event(**item) for item in raw]

EVENTS = load_events()
