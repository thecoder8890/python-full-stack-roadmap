<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Weather or news dashboard from a public API

- **Stable ID**: `project-weather-or-news-dashboard-from-a-public-api`
- **Level**: Beginner
- **Status**: `brief` — This is an **unexecuted project brief**. Implement it yourself using the Given/When/Then acceptance plan below.
- **Linked weekly task**: [W03 (M01 Python properly)](../../roadmap/01-python-properly/README.md#w03)
- **Suggested stack**: Django or Flask, requests, Redis

## User Problem & Smallest Useful MVP

Build a focused, testable implementation of **Weather or news dashboard from a public API** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.

## Acceptance Scenario (Given / When / Then)

> Given a local fake API provider that returns valid readings first and then times out, When the dashboard refreshes during the outage, Then it displays the last successful reading with its age and an accessible retry control.

- **Verification state**: Unexecuted test design — implement this assertion before claiming completion.

## Required Failure Cases & Test Plan

1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.
2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.
3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.

## Honest Portfolio Bullet Template

- *Built Weather or news dashboard from a public API (Django or Flask, requests, Redis) verified by automated acceptance tests covering both happy-path and failure scenarios.*

*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*

Back to [All Projects](../README.md)
