# FastAPI REST Service

A simple REST service with a welcome endpoint and a health check.

## Install

Install [uv](https://docs.astral.sh/uv/), then install the project dependencies:

```bash
uv sync
```

## Run

```bash
uv run uvicorn main:app --reload
```

The service is available at `http://127.0.0.1:8000`.

- `GET /` returns a welcome message.
- `GET /health` returns the service status.