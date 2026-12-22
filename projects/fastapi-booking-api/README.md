<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Same API rebuilt in FastAPI

- **Stable ID**: `project-same-api-rebuilt-in-fastapi`
- **Level**: Intermediate
- **Status**: `tested-implementation` — This project has runnable code and automated tests in `examples/`.
- **Linked weekly task**: [W22 (M07 FastAPI and async)](../../roadmap/07-fastapi-and-async/README.md#w22)
- **Suggested stack**: FastAPI, SQLAlchemy, Postgres

## User Problem & Smallest Useful MVP

Build a focused, testable implementation of **Same API rebuilt in FastAPI** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.

## Acceptance Scenario (Given / When / Then)

> Given the FastAPI booking API running against its own isolated database, When the exact DRF black-box contract suite C01-C14 runs unchanged against the FastAPI base URL, Then every assertion passes with matching status codes and error shapes.

- **Verification state**: Automated test suite included in `examples/`.

## Required Failure Cases & Test Plan

1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.
2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.
3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.

## Honest Portfolio Bullet Template

- *Built Same API rebuilt in FastAPI (FastAPI, SQLAlchemy, Postgres) verified by automated acceptance tests covering both happy-path and failure scenarios.*

*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*

Back to [All Projects](../README.md)
