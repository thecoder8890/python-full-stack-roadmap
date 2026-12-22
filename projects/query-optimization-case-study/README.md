<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Performance optimisation case study

- **Stable ID**: `project-performance-optimisation-case-study`
- **Level**: Intermediate
- **Status**: `tested-implementation` — This project has runnable code and automated tests in `examples/`.
- **Linked weekly task**: [W39 (M12 Performance)](../../roadmap/12-performance/README.md#w39)
- **Suggested stack**: django-debug-toolbar, Locust, Postgres

## User Problem & Smallest Useful MVP

Build a focused, testable implementation of **Performance optimisation case study** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.

## Acceptance Scenario (Given / When / Then)

> Given the slot-and-room list endpoint with an intentional N+1 pattern versus an optimized join/prefetch version, When measured at two page sizes, Then response payloads stay identical while query counts drop from O(N) to O(1) with raw measurements recorded.

- **Verification state**: Automated test suite included in `examples/`.

## Required Failure Cases & Test Plan

1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.
2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.
3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.

## Honest Portfolio Bullet Template

- *Built Performance optimisation case study (django-debug-toolbar, Locust, Postgres) verified by automated acceptance tests covering both happy-path and failure scenarios.*

*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*

Back to [All Projects](../README.md)
