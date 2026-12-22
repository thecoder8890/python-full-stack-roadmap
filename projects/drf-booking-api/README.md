<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# REST API with DRF: full CRUD and relationships

- **Stable ID**: `project-rest-api-with-drf-full-crud-and-relationships`
- **Level**: Intermediate
- **Status**: `tested-implementation` — This project has runnable code and automated tests in `examples/`.
- **Linked weekly task**: [W19 (M06 Django REST Framework)](../../roadmap/06-django-rest-framework/README.md#w19)
- **Suggested stack**: Django, DRF, Postgres

## User Problem & Smallest Useful MVP

Build a focused, testable implementation of **REST API with DRF: full CRUD and relationships** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.

## Acceptance Scenario (Given / When / Then)

> Given the Django REST Framework booking API with room CRUD and reservation endpoints, When a client attempts to delete a room that has an active reservation, Then the API refuses deletion without breaking referential integrity and passes C01-C14.

- **Verification state**: Automated test suite included in `examples/`.

## Required Failure Cases & Test Plan

1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.
2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.
3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.

## Honest Portfolio Bullet Template

- *Built REST API with DRF: full CRUD and relationships (Django, DRF, Postgres) verified by automated acceptance tests covering both happy-path and failure scenarios.*

*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*

Back to [All Projects](../README.md)
