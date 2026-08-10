from utils import get_last_balls


INNINGS = {
    1: {
        "innings_id": 1,
        "balls": [
            {
                "over_ball": "1.1",
                "striker": "Player A",
                "bowler": "Bowler A",
                "runs": 1,
                "wicket": False,
                "label": "1 run"
            },
            {
                "over_ball": "1.2",
                "striker": "Player B",
                "bowler": "Bowler A",
                "runs": 4,
                "wicket": False,
                "label": "FOUR"
            },
            {
                "over_ball": "1.3",
                "striker": "Player B",
                "bowler": "Bowler A",
                "runs": 0,
                "wicket": False,
                "label": "Dot ball"
            },
            {
                "over_ball": "1.4",
                "striker": "Player B",
                "bowler": "Bowler A",
                "runs": 2,
                "wicket": False,
                "label": "2 runs"
            },
            {
                "over_ball": "1.5",
                "striker": "Player B",
                "bowler": "Bowler A",
                "runs": 0,
                "wicket": True,
                "label": "WICKET"
            },
            {
                "over_ball": "1.6",
                "striker": "Player C",
                "bowler": "Bowler A",
                "runs": 1,
                "wicket": False,
                "label": "1 run"
            },
            {
                "over_ball": "2.1",
                "striker": "Player C",
                "bowler": "Bowler B",
                "runs": 2,
                "wicket": False,
                "label": "2 runs"
            },
            {
                "over_ball": "2.2",
                "striker": "Player C",
                "bowler": "Bowler B",
                "runs": 1,
                "wicket": False,
                "label": "1 run"
            },
            {
                "over_ball": "2.3",
                "striker": "Player A",
                "bowler": "Bowler B",
                "runs": 4,
                "wicket": False,
                "label": "FOUR"
            },
            {
                "over_ball": "2.4",
                "striker": "Player A",
                "bowler": "Bowler B",
                "runs": 0,
                "wicket": False,
                "label": "Dot ball"
            },
            {
                "over_ball": "2.5",
                "striker": "Player A",
                "bowler": "Bowler B",
                "runs": 1,
                "wicket": False,
                "label": "Wide"
            },
            {
                "over_ball": "2.6",
                "striker": "Player C",
                "bowler": "Bowler B",
                "runs": 3,
                "wicket": False,
                "label": "3 runs"
            }
        ]
    }
}


def get_recent_balls(innings_id: int):
    innings = INNINGS.get(innings_id)

    if innings is None:
        return None

    return get_last_balls(
        innings["balls"],
        6
    )