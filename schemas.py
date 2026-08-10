from pydantic import BaseModel


class RecentBallResponse(BaseModel):
    over_ball: str
    striker: str
    bowler: str
    runs: int
    wicket: bool
    label: str