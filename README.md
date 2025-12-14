# Backend Service
A small FastAPI backend that exposes a pipeline parsing endpoint.

# Frontend
Frontend is pushed [on this repo](https://github.com/foolhardy21/frontend-vs-assessment)

## Files
- [main.py](main.py) — app entrypoint
- [app/routes.py](app/routes.py) — API router
- [app/models.py](app/models.py) — Pydantic models
- [app/utils.py](app/utils.py) — helper functions
- [requirements.txt](requirements.txt) — Python dependencies
- [Dockerfile](Dockerfile) — container build

## Prerequisites
- Python 3.9+
- pip
- (Optional) Docker

## Install
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run (development)
```bash
uvicorn main:app --reload
```
The app serves a sanity route `GET /` and the parser at `POST /pipelines/parse`.

## Docker
Build and run:
```bash
docker build -t pipeline-backend .
docker run -p 8000:8000 pipeline-backend
```

## API

- GET /
  - Response: 200 OK
  - Body:
  ```json
  {"Ping":"Pong"}
  ```

- POST /pipelines/parse
  - Accepts JSON matching `PipelinePayload` (see [app/models.py](app/models.py))
  - Example payload:
  ```json
  {
    "nodes": [{"id": "A"}, {"id": "B"}],
    "edges": [{"source": "A", "target": "B"}]
  }
  ```
  - Example curl:
  ```bash
  curl -X POST http://localhost:8000/pipelines/parse \
    -H "Content-Type: application/json" \
    -d '{"nodes":[{"id":"A"},{"id":"B"}],"edges":[{"source":"A","target":"B"}]}'
  ```

## Notes
- Router is registered from [app/routes.py](app/routes.py) in [main.py](main.py).
- If you see import errors, run from the project root or set `PYTHONPATH=.`, e.g.:
```bash
PYTHONPATH=. uvicorn main:app --reload
```
