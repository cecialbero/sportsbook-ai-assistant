from fastapi import FastAPI, HTTPException
from datetime import date
from app.models import Event
from app.data import EVENTS
from app.models import BetSlip, SlipValidation
from app.rules import validate_slip

app = FastAPI(title="Kickoff API")


@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/events")
def list_events(league: str | None = None, day: date | None = None) -> list[Event]:
    events = EVENTS
    if league is not None:
        events = [e for e in events if e.league.lower() == league.lower()]
    if day is not None:
        events = [e for e in events if e.starts_at.date() == day]
    return events

@app.get("/events/{event_id}")
def get_event(event_id: str) -> Event:
    for event in EVENTS:
        if event.id == event_id:
            return event
    
    raise HTTPException(status_code=404, detail={"code": "EVENT_NOT_FOUND"})

@app.post("/bet-slip/validate")
def validate_bet_slip(slip: BetSlip) -> SlipValidation:
    return validate_slip(slip)
