from pydantic import BaseModel, Field
from datetime import datetime
from typing import Literal

class Odds(BaseModel):
    home: float = Field(gt=1)
    draw: float | None = Field(default=None, gt=1)
    away: float = Field(gt=1)


class Event(BaseModel):
    id: str
    home_team: str
    away_team: str
    league: str
    starts_at: datetime
    odds: Odds


class Selection(BaseModel):
    event_id: str
    outcome: Literal["home", "draw", "away"]
    odds: float


class BetSlip(BaseModel):
    selections: list[Selection]
    stake: float


class SlipError(BaseModel):
    code: str
    params: dict[str, str | float] = {}


class SlipValidation(BaseModel):
    valid: bool
    total_odds: float
    potential_payout: float
    errors: list[SlipError]
