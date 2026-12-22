<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Zero-downtime migration on a large table

- **Stable ID**: `project-zero-downtime-migration-on-a-large-table`
- **Level**: Advanced
- **Status**: `brief` — This is an **unexecuted project brief**. Implement it yourself using the Given/When/Then acceptance plan below.
- **Linked weekly task**: [W36 (M11 Deployment and operations)](../../roadmap/11-deployment-and-operations/README.md#w36)
- **Suggested stack**: Django or Alembic, Postgres

## User Problem & Smallest Useful MVP

Build a focused, testable implementation of **Zero-downtime migration on a large table** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.

## Acceptance Scenario (Given / When / Then)

> Given a populated bookings table undergoing an expand-backfill-contract migration, When the batch backfill is interrupted and resumed while old readers stay online, Then no rows are lost and the point of irreversible rollback is explicitly documented.

- **Verification state**: Unexecuted test design — implement this assertion before claiming completion.

## Required Failure Cases & Test Plan

1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.
2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.
3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.

## Honest Portfolio Bullet Template

- *Built Zero-downtime migration on a large table (Django or Alembic, Postgres) verified by automated acceptance tests covering both happy-path and failure scenarios.*

*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*

Back to [All Projects](../README.md)
