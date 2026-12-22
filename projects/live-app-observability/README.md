<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Observability for a live app

- **Stable ID**: `project-observability-for-a-live-app`
- **Level**: Intermediate
- **Status**: `brief` — This is an **unexecuted project brief**. Implement it yourself using the Given/When/Then acceptance plan below.
- **Linked weekly task**: [W37 (M11 Deployment and operations)](../../roadmap/11-deployment-and-operations/README.md#w37)
- **Suggested stack**: Sentry, structlog, Grafana or Better Stack

## User Problem & Smallest Useful MVP

Build a focused, testable implementation of **Observability for a live app** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.

## Acceptance Scenario (Given / When / Then)

> Given a controlled server error triggered on a booking endpoint, When traced from the client-visible request ID to structured logs, Then the error is diagnosable without leaking secrets and the simulated alert clears after recovery.

- **Verification state**: Unexecuted test design — implement this assertion before claiming completion.

## Required Failure Cases & Test Plan

1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.
2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.
3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.

## Honest Portfolio Bullet Template

- *Built Observability for a live app (Sentry, structlog, Grafana or Better Stack) verified by automated acceptance tests covering both happy-path and failure scenarios.*

*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*

Back to [All Projects](../README.md)
