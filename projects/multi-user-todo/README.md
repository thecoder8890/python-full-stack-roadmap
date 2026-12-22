<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# To-do app with user accounts

- **Stable ID**: `project-to-do-app-with-user-accounts`
- **Level**: Beginner
- **Status**: `brief` — This is an **unexecuted project brief**. Implement it yourself using the Given/When/Then acceptance plan below.
- **Linked weekly task**: [W16 (M05 Django core)](../../roadmap/05-django-core/README.md#w16)
- **Suggested stack**: Django, Postgres

## User Problem & Smallest Useful MVP

Build a focused, testable implementation of **To-do app with user accounts** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.

## Acceptance Scenario (Given / When / Then)

> Given two authenticated users who each create a task with the identical title 'Review slots', When user A completes their task and requests user B's task ID, Then user B's task remains incomplete and cross-user lookup returns 404 without leaking details.

- **Verification state**: Unexecuted test design — implement this assertion before claiming completion.

## Required Failure Cases & Test Plan

1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.
2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.
3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.

## Honest Portfolio Bullet Template

- *Built To-do app with user accounts (Django, Postgres) verified by automated acceptance tests covering both happy-path and failure scenarios.*

*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*

Back to [All Projects](../README.md)
