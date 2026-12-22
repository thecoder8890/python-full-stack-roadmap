<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# M03: Python at a professional level (Phase 1)

- **Source timeline**: Weeks 6-9 (public weeks: W07, W08, W09)
- **Objective**: Package a typed CLI with pyproject.toml, pytest fixtures, generators, context managers, and local CI checks.
- **Prerequisites**: M01, M02
- **Estimated effort**: 6–10 hours/week (setup time separate from practice)

## Why This Milestone Matters

Every exercise in M03 connects back to the shared room-booking domain so you can verify your work with real commands and tests without needing to watch video first.

## Weekly Assignments

### W07

**Assignment**: Package one CLI with a console entry point and type annotations

- **Evidence to save**: Install and run from a new virtual environment
- **Stable tracker ID**: `w07-package-one-cli-with-a-conso`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W08

**Assignment**: Add fixtures, parametrization, generators and context managers

- **Evidence to save**: Test output including an exception that still closes the file
- **Stable tracker ID**: `w08-add-fixtures-parametrization`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W09

**Assignment**: Add local lint, type and test commands with a CI workflow

- **Evidence to save**: A reproducible local run and workflow validation
- **Stable tracker ID**: `w09-add-local-lint-type-and-test`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

## Linked Projects

- [CLI tool packaged and published](../../projects/cli-booking-checker/README.md) (`tested-implementation`)

## Linked Interview Practice

- [Testing — `interview-testing-74`](../../interviews/testing.md#interview-testing-74)
- [Testing — `interview-testing-75`](../../interviews/testing.md#interview-testing-75)
- [Testing — `interview-testing-76`](../../interviews/testing.md#interview-testing-76)

## Completion Criterion

Mark `M03` complete only when every weekly evidence artifact above is saved and reproducible from a clean terminal session.

Navigation: [Previous: M02 The web and your tools](../02-the-web-and-your-tools/README.md) | [Full Roadmap](../../ROADMAP.md) | [Next: M04 Databases and SQL](../04-databases-and-sql/README.md)
