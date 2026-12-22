<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# URL shortener with click analytics

- **Stable ID**: `project-url-shortener-with-click-analytics`
- **Level**: Beginner
- **Status**: `brief` — This is an **unexecuted project brief**. Implement it yourself using the Given/When/Then acceptance plan below.
- **Linked weekly task**: [W14 (M05 Django core)](../../roadmap/05-django-core/README.md#w14)
- **Suggested stack**: FastAPI or Django, Postgres, Redis

## User Problem & Smallest Useful MVP

Build a focused, testable implementation of **URL shortener with click analytics** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.

## Acceptance Scenario (Given / When / Then)

> Given a deterministic fixture that forces a short-code collision, When a new URL is submitted, Then the existing destination remains intact and a distinct code is generated within bounded retries.

- **Verification state**: Unexecuted test design — implement this assertion before claiming completion.

## Required Failure Cases & Test Plan

1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.
2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.
3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.

## Honest Portfolio Bullet Template

- *Built URL shortener with click analytics (FastAPI or Django, Postgres, Redis) verified by automated acceptance tests covering both happy-path and failure scenarios.*

*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*

Back to [All Projects](../README.md)
