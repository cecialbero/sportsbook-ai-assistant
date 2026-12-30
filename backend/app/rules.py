from app.data import EVENTS
from app.models import BetSlip, SlipError, SlipValidation

MIN_STAKE = 1
MAX_STAKE = 1000
MAX_SELECTIONS = 5

EVENTS_BY_ID = {event.id: event for event in EVENTS}


def validate_slip(slip: BetSlip) -> SlipValidation:
    errors: list[SlipError] = []
    total_odds = 1.0
    seen: set[str] = set()

    if slip.stake < MIN_STAKE:
        errors.append(SlipError(code="STAKE_TOO_LOW", params={"min": MIN_STAKE}))
    if slip.stake > MAX_STAKE:
        errors.append(SlipError(code="STAKE_TOO_HIGH", params={"max": MAX_STAKE}))
    if len(slip.selections) == 0:
        errors.append(SlipError(code="EMPTY_SLIP"))
    if len(slip.selections) > MAX_SELECTIONS:
        errors.append(SlipError(code="TOO_MANY_SELECTIONS", params={"max_selections": MAX_SELECTIONS}))

    for selection in slip.selections:
        if selection.event_id in seen:
            errors.append(SlipError(code="DUPLICATE_EVENT", params={"event_id": selection.event_id}))
            continue

        seen.add(selection.event_id)

        event = EVENTS_BY_ID.get(selection.event_id)
        if event is None:
            errors.append(SlipError(code="EVENT_NOT_FOUND", params={"event_id": selection.event_id}))
            continue

        current_odds = getattr(event.odds, selection.outcome)
        if current_odds is None:
            errors.append(SlipError(code="OUTCOME_NOT_AVAILABLE", params={"event_id": selection.event_id}))
            continue
        if current_odds != selection.odds:
            errors.append(SlipError(code="ODDS_CHANGED", params={"event_id": selection.event_id, "current_odds": current_odds}))

        total_odds *= current_odds

    valid = len(errors) == 0
    return SlipValidation(
        valid=valid,
        total_odds=round(total_odds, 2),
        potential_payout=round(slip.stake * total_odds, 2) if valid else 0,
        errors=errors,
    )
