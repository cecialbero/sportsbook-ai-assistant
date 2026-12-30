from app.models import BetSlip, Selection
from app.rules import validate_slip
from app.data import EVENTS

COWBOYS = Selection(event_id="evt-001", outcome="home", odds=11.11)


def error_codes(slip: BetSlip) -> list[str]:
    return [error.code for error in validate_slip(slip).errors]


def test_valid_slip():
    result = validate_slip(BetSlip(stake=10, selections=[COWBOYS]))
    assert result.valid is True
    assert result.potential_payout == 111.1


def test_duplicate_event():
    slip = BetSlip(stake=10, selections=[COWBOYS, COWBOYS])
    assert error_codes(slip) == ["DUPLICATE_EVENT"]


def test_stake_too_low():
    slip = BetSlip(stake=0.4, selections=[COWBOYS])
    assert error_codes(slip) == ["STAKE_TOO_LOW"]


def test_stake_too_high():
    slip = BetSlip(stake=4000, selections=[COWBOYS])
    assert error_codes(slip) == ["STAKE_TOO_HIGH"]


def test_empty_slip():
    slip = BetSlip(stake=23, selections=[])
    assert error_codes(slip) == ["EMPTY_SLIP"]


def test_too_many_selections():
    slip = BetSlip(stake=10, selections = [
        Selection(event_id=event.id, outcome="home", odds=event.odds.home)
        for event in EVENTS[:6]
    ])
    assert error_codes(slip) == ["TOO_MANY_SELECTIONS"]


def test_event_not_found():
    slip = BetSlip(stake=23, selections=[Selection(event_id="evt-999", outcome="home", odds=11.11)])
    assert error_codes(slip) == ["EVENT_NOT_FOUND"]


def test_odds_changed():
    old_odds = Selection(event_id="evt-001", outcome="home", odds=5.0)
    slip = BetSlip(stake=10, selections=[old_odds])
    assert error_codes(slip) == ["ODDS_CHANGED"]
