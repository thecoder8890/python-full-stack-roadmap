<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Personal portfolio with a Django blog

- **Stable ID**: `project-personal-portfolio-with-a-django-blog`
- **Level**: Beginner
- **Status**: `brief` — This is an **unexecuted project brief**. Implement it yourself using the Given/When/Then acceptance plan below.
- **Linked weekly task**: [W15 (M05 Django core)](../../roadmap/05-django-core/README.md#w15)
- **Suggested stack**: Django, Postgres, Railway or Render

## User Problem & Smallest Useful MVP

Build a focused, testable implementation of **Personal portfolio with a Django blog** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.

## Acceptance Scenario (Given / When / Then)

> Given a database with one published post and one draft post, When an anonymous visitor loads the list, searches for the draft title, or visits the draft URL directly, Then only the published post is visible, drafts return 404, and an empty blog renders an accessible empty state.

- **Verification state**: Unexecuted test design — implement this assertion before claiming completion.

## Required Failure Cases & Test Plan

1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.
2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.
3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.

## Honest Portfolio Bullet Template

- *Built Personal portfolio with a Django blog (Django, Postgres, Railway or Render) verified by automated acceptance tests covering both happy-path and failure scenarios.*

*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*

Back to [All Projects](../README.md)
