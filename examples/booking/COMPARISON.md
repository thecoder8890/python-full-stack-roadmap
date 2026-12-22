# Django REST Framework vs FastAPI: Side-by-Side Comparison

Both backends implement the exact same [booking API contract](contract/CONTRACT.md) against isolated databases and pass the same black-box contract suite ([`contract/test_contract.py`](contract/test_contract.py)).

## Where to Inspect Each Concern

| Concern | Django REST Framework (`drf/`) | FastAPI (`fastapi/`) | Key Trade-Off |
| --- | --- | --- | --- |
| **Routing** | [`drf/booking_drf/urls.py`](drf/booking_drf/urls.py) | [`fastapi/app.py`](fastapi/app.py) | DRF separates URL conf from view classes; FastAPI co-locates route decorators with handlers. |
| **Validation & Serialization** | [`drf/bookings/serializers.py`](drf/bookings/serializers.py) | [`fastapi/app.py`](fastapi/app.py) (Pydantic `ConfigDict(extra="forbid")`) | DRF defaults to HTTP `400` and silently ignores unknown fields unless customized; FastAPI defaults to `422` and enforces strict types via Pydantic. Both are normalized here to match the contract. |
| **Database Constraint** | [`drf/bookings/models.py`](drf/bookings/models.py) (`UniqueConstraint` with `condition=Q(cancelled_at__isnull=True)`) | [`fastapi/db.py`](fastapi/db.py) & [`fastapi/alembic_migration_001.sql`](fastapi/alembic_migration_001.sql) | Both rely on the exact same partial unique index in PostgreSQL/SQLite; neither trusts a preflight `SELECT`. |
| **Transaction & Conflict Mapping** | [`drf/bookings/views.py`](drf/bookings/views.py) (`transaction.atomic()` + `IntegrityError`) | [`fastapi/db.py`](fastapi/db.py) (explicit transaction + constraint check) | Both roll back cleanly before returning `409 slot_taken`, keeping the connection usable (C12). |
| **Auth & Permissions** | [`drf/bookings/views.py`](drf/bookings/views.py) (explicit bearer auth + queryset filtering) | [`fastapi/app.py`](fastapi/app.py) (`Depends(get_current_user)`) | DRF integrates tightly with Django's User/Session/Admin stack; FastAPI's `Depends` makes per-route dependency overrides trivial in tests. |
| **Error Normalization** | [`drf/bookings/exceptions.py`](drf/bookings/exceptions.py) | [`fastapi/app.py`](fastapi/app.py) (`@app.exception_handler`) | Explicit custom exception handlers are required in both frameworks to guarantee identical JSON error shapes across stacks. |
| **Testing** | Shared black-box [`contract/test_contract.py`](contract/test_contract.py) | Shared black-box [`contract/test_contract.py`](contract/test_contract.py) | Black-box HTTP tests prove true contract parity without framework-specific mocks. |

## Tracing One Request: Browser -> Database -> Browser

```mermaid
sequenceDiagram
  participant UI as Browser UI (web/app.js)
  participant API as Selected Backend (/drf or /fastapi)
  participant DB as Isolated Database (SQLite/PostgreSQL)
  UI->>API: POST /bookings {"slot_id": 101} + Bearer token
  API->>API: Verify auth (401) -> JSON (400) -> schema (422)
  API->>DB: BEGIN; Check slot exists (404) & future (409 slot_closed)
  API->>DB: INSERT INTO bookings (user_id, slot_id, created_at)
  alt First writer
    DB-->>API: COMMIT OK (id=501)
    API-->>UI: 201 Created {"id": 501, "slot_id": 101, "status": "active"}
  else Competing writer
    DB-->>API: UniqueViolation (uq_active_booking_per_slot) -> ROLLBACK
    API-->>UI: 409 Conflict {"error": {"code": "slot_taken", ...}}
    UI->>API: GET /slots (refresh availability, keep user in control)
  end
```

*Note: `/drf` and `/fastapi` use independent databases so they never compete with each other; run the two-user race against one selected backend at a time.*

## When Each Framework Is the Better Choice

- **Choose Django + DRF** when your product benefits from built-in migrations, admin tooling, mature session/CSRF auth, server-rendered views alongside APIs, and strong team conventions.
- **Choose FastAPI** when you are building a pure JSON API or async I/O service where Pydantic validation, automatic OpenAPI schemas, and lightweight `Depends` composition fit your team's architecture.

## Benchmark Method & Measurement Policy

Performance numbers are **not published** until measured reproducibly on the same machine, dataset, worker count, and PostgreSQL instance across at least three repeated runs (separating read-only `GET /slots` traffic from contested `POST /bookings` writes, reporting median and p95/p99 latency with units and sample size). Never infer production capacity from a laptop demo.
