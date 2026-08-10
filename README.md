# Khel AI - Recent Balls API

## Objective

The Recent Balls API provides a lightweight view of the most recent ball events in a cricket innings. It returns the latest six ball events in correct chronological order, including the over-ball identifier, striker, bowler, runs, wicket status, and a human-friendly event label.

## Endpoint

GET /innings/{innings_id}/recent-balls

## Example

GET /innings/1/recent-balls

## Response

The API returns:

- Over-ball identifier
- Striker
- Bowler
- Runs
- Wicket status
- Human-friendly ball label

## Run locally

uvicorn main:app --reload

## Swagger documentation

/docs