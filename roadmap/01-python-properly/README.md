<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# M01: Python properly (Phase 0)

- **Source timeline**: Weeks 1-4 (public weeks: W01, W02, W03, W04)
- **Objective**: Write clean standard-library Python scripts with strict input validation, predictable exit codes, and zero external dependencies.
- **Prerequisites**: None — works before installing pip, Docker, or a database.
- **Estimated effort**: 6–10 hours/week (practice), +1 hour one-time Python install (setup time separate from practice)

## Why This Milestone Matters

Every exercise in M01 connects back to the shared room-booking domain so you can verify your work with real commands and tests without needing to watch video first.

## Weekly Assignments

### W01

**Assignment**: Run the duplicate checker and trace the first four rows

- **Evidence to save**: A passing clean run and an explanation of the duplicate exit code
- **Stable tracker ID**: `w01-run-the-duplicate-checker-an`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 examples/first-booking/check.py examples/first-booking/clean.csv
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W02

**Assignment**: Build a file organizer with a dry run

- **Evidence to save**: A temporary directory test showing collisions leave originals intact
- **Stable tracker ID**: `w02-build-a-file-organizer-with`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 examples/first-booking/check.py examples/first-booking/clean.csv
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W03

**Assignment**: Create a local HTTP client for a fixture server

- **Evidence to save**: Successful JSON parsing and a handled timeout
- **Stable tracker ID**: `w03-create-a-local-http-client-f`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 examples/first-booking/check.py examples/first-booking/clean.csv
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W04

**Assignment**: Turn the checker into a CSV report generator

- **Evidence to save**: Three repeatable CLI demos with sample files
- **Stable tracker ID**: `w04-turn-the-checker-into-a-csv`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 examples/first-booking/check.py examples/first-booking/clean.csv
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

## Linked Skills

- `skill-python-core-syntax-data-types-control-flow` (foundation): Syntax, data types, control flow — Parse three valid bookings and reject an empty room without losing leading zeros.
- `skill-python-core-functions-args-kwargs-scope` (foundation): Functions, args, kwargs, scope — Separate parsing from printing and test positional and keyword calls.
- `skill-python-core-comprehensions-and-generators` (core): Comprehensions and generators — Stop a CSV generator after three matches and count lines consumed.
- `skill-python-core-oop-classes-inheritance-dunder-methods` (foundation): OOP: classes, inheritance, dunder methods — Represent a slot as a value object and check equality and readable output.
- `skill-python-core-decorators-and-closures` (core): Decorators and closures — Wrap a service function with timing while preserving its name and return value.
- `skill-python-core-context-managers-and-with` (core): Context managers and with — Show cleanup after a deliberate exception in a temporary file operation.
- `skill-python-core-exceptions-and-custom-error-types` (foundation): Exceptions and custom error types — Map a domain conflict to a specific exception without hiding unrelated errors.
- `skill-python-core-type-hints-and-mypy` (core): Type hints and mypy — Catch a possible missing booking with a static type check and fix it.
- `skill-python-core-the-standard-library-collections-itertools-d` (core): The standard library (collections, itertools, datetime, pathlib) — Group reservations using collections and produce a report using pathlib and csv.
- `skill-python-core-virtual-environments-and-dependency-manageme` (foundation): Virtual environments and dependency management — Rebuild the CLI environment from documented dependencies on a clean checkout.
- `skill-python-core-async-await-and-asyncio` (core): async/await and asyncio — Run two simulated I/O waits concurrently and cancel one with cleanup.
- `skill-python-core-the-gil-and-concurrency-options` (advanced): The GIL and concurrency options — Choose between a process, thread and coroutine for three tasks and state interpreter assumptions.

## Linked Projects

- [CLI tool packaged and published](../../projects/cli-booking-checker/README.md) (`tested-implementation`)

## Linked Interview Practice

- [Python — `interview-python-5`](../../interviews/python.md#interview-python-5)
- [Python — `interview-python-6`](../../interviews/python.md#interview-python-6)
- [Python — `interview-python-7`](../../interviews/python.md#interview-python-7)
- [Python — `interview-python-8`](../../interviews/python.md#interview-python-8)
- [Python — `interview-python-9`](../../interviews/python.md#interview-python-9)

## Completion Criterion

Mark `M01` complete only when every weekly evidence artifact above is saved and reproducible from a clean terminal session.

Navigation: [Start Here](../../START-HERE.md) | [Full Roadmap](../../ROADMAP.md) | [Next: M02 The web and your tools](../02-the-web-and-your-tools/README.md)
