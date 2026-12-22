<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# JWT authentication with refresh rotation

- **Stable ID**: `project-jwt-authentication-with-refresh-rotation`
- **Level**: Intermediate
- **Status**: `brief` — This is an **unexecuted project brief**. Implement it yourself using the Given/When/Then acceptance plan below.
- **Linked weekly task**: [W31 (M10 Security and quality)](../../roadmap/10-security-and-quality/README.md#w31)
- **Suggested stack**: DRF Simple JWT or FastAPI, Redis

## User Problem & Smallest Useful MVP

Build a focused, testable implementation of **JWT authentication with refresh rotation** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.

## Acceptance Scenario (Given / When / Then)

> Given a maintained JWT library and a controlled clock, When a refresh token expires, is rotated, or is revoked on logout, Then old refresh tokens are rejected and synthetic accounts cannot reuse revoked tokens.

- **Verification state**: Unexecuted test design — implement this assertion before claiming completion.

## Required Failure Cases & Test Plan

1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.
2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.
3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.

## Honest Portfolio Bullet Template

- *Built JWT authentication with refresh rotation (DRF Simple JWT or FastAPI, Redis) verified by automated acceptance tests covering both happy-path and failure scenarios.*

*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*

Back to [All Projects](../README.md)
