<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Full text search over a real corpus

- **Stable ID**: `project-full-text-search-over-a-real-corpus`
- **Level**: Advanced
- **Status**: `brief` — This is an **unexecuted project brief**. Implement it yourself using the Given/When/Then acceptance plan below.
- **Linked weekly task**: [W12 (M04 Databases and SQL)](../../roadmap/04-databases-and-sql/README.md#w12)
- **Suggested stack**: Django, Postgres or OpenSearch

## User Problem & Smallest Useful MVP

Build a focused, testable implementation of **Full text search over a real corpus** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.

## Acceptance Scenario (Given / When / Then)

> Given a small original corpus of room notes and guides, When searched, Then title matches rank above body matches with deterministic tie ordering and zero-match queries show a helpful empty state.

- **Verification state**: Unexecuted test design — implement this assertion before claiming completion.

## Required Failure Cases & Test Plan

1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.
2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.
3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.

## Honest Portfolio Bullet Template

- *Built Full text search over a real corpus (Django, Postgres or OpenSearch) verified by automated acceptance tests covering both happy-path and failure scenarios.*

*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*

Back to [All Projects](../README.md)
