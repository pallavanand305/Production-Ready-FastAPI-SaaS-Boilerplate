# Production-Ready FastAPI SaaS Boilerplate

A FastAPI SaaS backend boilerplate with API versioning, middleware, and structured startup/shutdown hooks.

## What it does

- Creates a FastAPI app with versioned API routing (`/api/v1`).
- Registers custom middleware for:
  - request logging
  - tenant context
  - rate limiting
  - security headers / request size limits / HTTPS redirect handling
- Initializes database connection on startup and exposes a root endpoint with docs/health links.

## Tech stack

- Python, FastAPI, Uvicorn
- Pydantic / settings-based configuration
- SQLAlchemy-style session initialization (`app.db.session.init_db`)
- Alembic / Docker assets present in repo

## Project layout

- `app/` – application code (API, core config/logging, middleware, DB session)
- `alembic/` – migrations
- `scripts/` – helper scripts
- `terraform/` – infrastructure scaffolding
- `Dockerfile`, `Makefile`, `pyproject.toml` – project tooling

## Setup

### Prerequisites

- Python 3.x

### Install

```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
pip install -e .
```

(Or install dependencies using your preferred workflow based on `pyproject.toml`.)

### Configure

Create a `.env` file based on the settings expected by `app.core.config` (see code/config module).

## Run

```bash
uvicorn app.main:app --reload
```

## Usage example

```bash
curl http://localhost:8000/
```

Open docs:

```text
http://localhost:8000/docs
```
