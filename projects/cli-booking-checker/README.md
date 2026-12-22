<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# CLI tool packaged and published

- **Stable ID**: `project-cli-tool-packaged-and-published`
- **Level**: Beginner
- **Status**: `tested-implementation` — This project has runnable code and automated tests in `examples/`.
- **Linked weekly task**: [W07 (M03 Python at a professional level)](../../roadmap/03-python-at-a-professional-level/README.md#w07)
- **Suggested stack**: Python, pytest, PyPI

## User Problem & Smallest Useful MVP

Build a focused, testable implementation of **CLI tool packaged and published** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.

## Acceptance Scenario (Given / When / Then)

> Given a built wheel of the booking duplicate checker, When installed into a fresh virtual environment outside the source directory and executed against clean.csv and sample.csv, Then clean exits 0 and sample exits 1 with exact duplicate diagnostics.

- **Verification state**: Automated test suite included in `examples/`.

## Required Failure Cases & Test Plan

1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.
2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.
3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.

## Honest Portfolio Bullet Template

- *Built CLI tool packaged and published (Python, pytest, PyPI) verified by automated acceptance tests covering both happy-path and failure scenarios.*

*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*

Back to [All Projects](../README.md)
