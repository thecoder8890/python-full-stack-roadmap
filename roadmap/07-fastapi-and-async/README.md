<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# M07: FastAPI and async (Phase 3)

- **Source timeline**: Weeks 20-23 (public weeks: W21, W22, W23)
- **Objective**: Rebuild the identical booking contract in FastAPI with Pydantic validation, dependency injection, and transaction isolation, then compare trade-offs.
- **Prerequisites**: M06
- **Estimated effort**: 8–12 hours/week (setup time separate from practice)

## Why This Milestone Matters

Every exercise in M07 connects back to the shared room-booking domain so you can verify your work with real commands and tests without needing to watch video first.

## Weekly Assignments

### W21

**Assignment**: Build the equivalent FastAPI routes

- **Evidence to save**: Matching success responses against its own seeded database
- **Stable tracker ID**: `w21-build-the-equivalent-fastapi`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W22

**Assignment**: Add request validation, dependency injection and transaction handling

- **Evidence to save**: Failure responses match the shared error format
- **Stable tracker ID**: `w22-add-request-validation-depen`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W23

**Assignment**: Compare both backends on the same workload

- **Evidence to save**: A reproducible script with honest results or an explicit unmeasured status
- **Stable tracker ID**: `w23-compare-both-backends-on-the`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

## Linked Skills

- `skill-fastapi-path-operations-parameters-and-routing` (core): Path operations, parameters and routing — Validate a path ID and a bounded query parameter in a FastAPI route.
- `skill-fastapi-pydantic-models-and-validation` (core): Pydantic models and validation — Reject a malformed request and normalize validation details.
- `skill-fastapi-dependency-injection-depends` (core): Dependency injection (Depends) — Override a dependency in a test and restore it after the test.
- `skill-fastapi-async-endpoints-and-concurrency` (core): Async endpoints and concurrency — Demonstrate why synchronous database work can delay other async requests.
- `skill-fastapi-automatic-openapi-documentation` (core): Automatic OpenAPI documentation — Compare the generated API schema against a documented success and error example.
- `skill-fastapi-background-tasks-and-lifespan-events` (core): Background tasks and lifespan events — Prove startup resources close when the test application exits.
- `skill-fastapi-testing-with-testclient-and-pytest` (core): Testing with TestClient and pytest — Run the same API test under two dependency configurations.
- `skill-flask-routing-blueprints-and-app-factory-pattern` (core): Routing, blueprints and app factory pattern — Create two isolated Flask applications with one shared blueprint.
- `skill-flask-jinja2-templating` (core): Jinja2 templating — Render a Flask template with safe defaults for missing values.
- `skill-flask-flask-extensions-sqlalchemy-migrate-login` (core): Flask extensions (SQLAlchemy, Migrate, Login) — Configure a Flask extension through the application factory and test isolation.
- `skill-flask-application-context-and-request-context` (advanced): Application context and request context — Show which operations require an app context and which require a request context.

## Linked Projects

- [Same API rebuilt in FastAPI](../../projects/fastapi-booking-api/README.md) (`tested-implementation`)

## Linked Interview Practice

- [FastAPI — `interview-fastapi-34`](../../interviews/fastapi.md#interview-fastapi-34)
- [FastAPI — `interview-fastapi-35`](../../interviews/fastapi.md#interview-fastapi-35)
- [FastAPI — `interview-fastapi-36`](../../interviews/fastapi.md#interview-fastapi-36)
- [FastAPI — `interview-fastapi-37`](../../interviews/fastapi.md#interview-fastapi-37)
- [FastAPI — `interview-fastapi-38`](../../interviews/fastapi.md#interview-fastapi-38)

## Completion Criterion

Mark `M07` complete only when every weekly evidence artifact above is saved and reproducible from a clean terminal session.

Navigation: [Previous: M06 Django REST Framework](../06-django-rest-framework/README.md) | [Full Roadmap](../../ROADMAP.md) | [Next: M08 Frontend enough to ship](../08-frontend-enough-to-ship/README.md)
