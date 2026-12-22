<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# CI/CD pipeline with tests and deploy

- **Stable ID**: `project-ci-cd-pipeline-with-tests-and-deploy`
- **Level**: Intermediate
- **Status**: `brief` — This is an **unexecuted project brief**. Implement it yourself using the Given/When/Then acceptance plan below.
- **Linked weekly task**: [W36 (M11 Deployment and operations)](../../roadmap/11-deployment-and-operations/README.md#w36)
- **Suggested stack**: GitHub Actions, Docker, any host

## User Problem & Smallest Useful MVP

Build a focused, testable implementation of **CI/CD pipeline with tests and deploy** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.

## Acceptance Scenario (Given / When / Then)

> Given a repository CI workflow and an isolated fixture containing a failing test, When the pipeline runs, Then the check fails and blocks release preparation while external deployment remains disabled by default.

- **Verification state**: Unexecuted test design — implement this assertion before claiming completion.

## Required Failure Cases & Test Plan

1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.
2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.
3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.

## Honest Portfolio Bullet Template

- *Built CI/CD pipeline with tests and deploy (GitHub Actions, Docker, any host) verified by automated acceptance tests covering both happy-path and failure scenarios.*

*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*

Back to [All Projects](../README.md)
