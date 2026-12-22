<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Booking system with availability logic

- **Stable ID**: `project-booking-system-with-availability-logic`
- **Level**: Intermediate
- **Status**: `tested-implementation` — This project has runnable code and automated tests in `examples/`.
- **Linked weekly task**: [W19 (M06 Django REST Framework)](../../roadmap/06-django-rest-framework/README.md#w19)
- **Suggested stack**: Django, Postgres

## User Problem & Smallest Useful MVP

Build a focused, testable implementation of **Booking system with availability logic** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.

## Acceptance Scenario (Given / When / Then)

> Given one free slot in PostgreSQL, When two authenticated users submit concurrent reservations, Then exactly one receives 201 and one receives 409 slot_taken; after cancellation, a third booking succeeds with a new ID.

- **Verification state**: Automated test suite included in `examples/`.

## Required Failure Cases & Test Plan

1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.
2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.
3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.

## Honest Portfolio Bullet Template

- *Built Booking system with availability logic (Django, Postgres) verified by automated acceptance tests covering both happy-path and failure scenarios.*

*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*

Back to [All Projects](../README.md)
