# Flagship Booking App: DRF vs FastAPI + Browser UI

Run the same room-booking contract against two independent Python backends ([Django REST Framework](drf/) and [FastAPI](fastapi/)) and compare validation, permissions, transactions, and tests.

See [`COMPARISON.md`](COMPARISON.md) for the side-by-side breakdown and [`contract/CONTRACT.md`](contract/CONTRACT.md) for the exact API specification.

## Prerequisites

- **No-Docker quick tests (SQLite concurrency + N+1 optimization demo)**: Python 3.10+ (standard library only).
- **Single-backend FastAPI run**: Python 3.10+ + `pip install -r examples/booking/fastapi/requirements.txt`.
- **Single-backend DRF run**: Python 3.10+ + `pip install -r examples/booking/drf/requirements.txt`.
- **Full stack with PostgreSQL + Nginx UI**: Docker & Docker Compose.

## 1. Run One Backend at a Time

### FastAPI (port `8001`)
```bash
python3 -m venv .venv-fastapi && source .venv-fastapi/bin/activate
pip install -r examples/booking/fastapi/requirements.txt
PYTHONPATH=examples/booking/fastapi uvicorn app:app --host 127.0.0.1 --port 8001
```

Run the shared black-box contract suite (C01–C14) in-process (no separate server needed) or against a running base URL:
```bash
python3 -m unittest examples/booking/contract/test_contract.py -v
```

### Django REST Framework (port `8000`)
```bash
python3 -m venv .venv-drf && source .venv-drf/bin/activate
pip install -r examples/booking/drf/requirements.txt
python3 examples/booking/drf/manage.py migrate
python3 examples/booking/drf/manage.py seed_booking_data
python3 examples/booking/drf/manage.py runserver 127.0.0.1:8000
```

Point `BOOKING_BASE_URL` at the local DRF server (port `8000`) and run the **exact same** `examples/booking/contract/test_contract.py` suite.

## 2. Run Both Stacks + Browser UI with Docker Compose (PostgreSQL)

```bash
cp examples/booking/infra/.env.example examples/booking/infra/.env
docker compose -f examples/booking/infra/docker-compose.yml up --build -d
```

- Open the browser UI on local port `8080` (switches between `/fastapi` and `/drf` on the same origin).
- **Stop services without deleting local bookings**:
  ```bash
  docker compose -f examples/booking/infra/docker-compose.yml stop
  ```
- **Stop services and delete local PostgreSQL volumes**:
  ```bash
  docker compose -f examples/booking/infra/docker-compose.yml down -v
  ```

## 3. Query Optimization Demo (N+1 vs Single JOIN)

Run the standalone SQLite query-count proof (no external packages required):
```bash
python3 examples/booking/query_optimization_demo.py
```

## Common Fix

If port `8000`, `8001`, or `8080` is already in use, stop the conflicting local process or start the server on an alternate port (e.g. `--port 8011`) and update `BOOKING_BASE_URL` accordingly.
