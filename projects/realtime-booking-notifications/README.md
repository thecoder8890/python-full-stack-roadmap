<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Real-time chat or notifications

- **Stable ID**: `project-real-time-chat-or-notifications`
- **Level**: Intermediate
- **Status**: `brief` — This is an **unexecuted project brief**. Implement it yourself using the Given/When/Then acceptance plan below.
- **Linked weekly task**: [W30 (M09 Background work and real-time)](../../roadmap/09-background-work-and-real-time/README.md#w30)
- **Suggested stack**: Django Channels or FastAPI WS, Redis

## User Problem & Smallest Useful MVP

Build a focused, testable implementation of **Real-time chat or notifications** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.

## Acceptance Scenario (Given / When / Then)

> Given a notification client that disconnects while two booking events occur, When it reconnects with its last seen event ID, Then it recovers both missed events without duplicating already-rendered notifications.

- **Verification state**: Unexecuted test design — implement this assertion before claiming completion.

## Required Failure Cases & Test Plan

1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.
2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.
3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.

## Honest Portfolio Bullet Template

- *Built Real-time chat or notifications (Django Channels or FastAPI WS, Redis) verified by automated acceptance tests covering both happy-path and failure scenarios.*

*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*

Back to [All Projects](../README.md)
