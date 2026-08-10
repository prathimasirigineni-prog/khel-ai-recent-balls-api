from fastapi import FastAPI, HTTPException

from schemas import RecentBallResponse
from services import get_recent_balls


app = FastAPI(
    title="Khel AI - Recent Balls API",
    description="API for retrieving recent cricket ball events.",
    version="1.0.0",
)


@app.get("/")
def root():
    return {
        "message": "Khel AI Recent Balls API is running"
    }


@app.get(
    "/innings/{innings_id}/recent-balls",
    response_model=list[RecentBallResponse]
)
def recent_balls(innings_id: int):
    summary = get_recent_balls(innings_id)

    if summary is None:
        raise HTTPException(
            status_code=404,
            detail="Innings not found"
        )

    return summary