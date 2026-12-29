from pydantic import BaseModel, Field
from datetime import datetime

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
