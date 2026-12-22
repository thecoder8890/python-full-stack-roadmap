<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Blog with HTMX interactivity

- **Stable ID**: `project-blog-with-htmx-interactivity`
- **Level**: Intermediate
- **Status**: `brief` — This is an **unexecuted project brief**. Implement it yourself using the Given/When/Then acceptance plan below.
- **Linked weekly task**: [W26 (M08 Frontend enough to ship)](../../roadmap/08-frontend-enough-to-ship/README.md#w26)
- **Suggested stack**: Django, HTMX, Tailwind

## User Problem & Smallest Useful MVP

Build a focused, testable implementation of **Blog with HTMX interactivity** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.

## Acceptance Scenario (Given / When / Then)

> Given a server-rendered blog enhanced with HTMX filtering, When a user filters articles with JS enabled it swaps only the list fragment and updates history, and When JavaScript is disabled standard links still render the filtered page.

- **Verification state**: Unexecuted test design — implement this assertion before claiming completion.

## Required Failure Cases & Test Plan

1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.
2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.
3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.

## Honest Portfolio Bullet Template

- *Built Blog with HTMX interactivity (Django, HTMX, Tailwind) verified by automated acceptance tests covering both happy-path and failure scenarios.*

*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*

Back to [All Projects](../README.md)
