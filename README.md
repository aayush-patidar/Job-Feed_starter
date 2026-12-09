# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed, and `jobfeed/api.py` exposes it via FastAPI.

## Setup

```bash
pip install -r requirements.txt
```

## Run Tests

```bash
pytest -q
```

## Start the API

```bash
python -m uvicorn jobfeed.api:app --reload
```

- API endpoint: `http://127.0.0.1:8000/jobs` (e.g. `/jobs?city=Pune&q=analyst`)
- Swagger docs: `http://127.0.0.1:8000/docs`
