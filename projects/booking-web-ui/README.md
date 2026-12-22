<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Django app with a React frontend

- **Stable ID**: `project-django-app-with-a-react-frontend`
- **Level**: Intermediate
- **Status**: `tested-implementation` — This project has runnable code and automated tests in `examples/`.
- **Linked weekly task**: [W25 (M08 Frontend enough to ship)](../../roadmap/08-frontend-enough-to-ship/README.md#w25)
- **Suggested stack**: Django, DRF, React, Vite

## User Problem & Smallest Useful MVP

Build a focused, testable implementation of **Django app with a React frontend** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.

## Acceptance Scenario (Given / When / Then)

> Given the browser UI switching between rooms or backends while a slow request is in flight, When the stale response arrives after the newer one, Then the UI discards the stale response, renders only the active selection, and supports retry.

- **Verification state**: Automated test suite included in `examples/`.

## Required Failure Cases & Test Plan

1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.
2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.
3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.

## Honest Portfolio Bullet Template

- *Built Django app with a React frontend (Django, DRF, React, Vite) verified by automated acceptance tests covering both happy-path and failure scenarios.*

*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*

Back to [All Projects](../README.md)
