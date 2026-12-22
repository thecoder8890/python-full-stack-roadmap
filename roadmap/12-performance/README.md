<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# M12: Performance (Phase 5)

- **Source timeline**: Weeks 37-41 (public weeks: W38, W39, W40, W41)
- **Objective**: Measure baseline latency, eliminate N+1 queries, evaluate one index and one cache policy, and explain benchmark variance honestly.
- **Prerequisites**: M11
- **Estimated effort**: 6–10 hours/week (setup time separate from practice)

## Why This Milestone Matters

Every exercise in M12 connects back to the shared room-booking domain so you can verify your work with real commands and tests without needing to watch video first.

## Weekly Assignments

### W38

**Assignment**: Measure the slowest list endpoint

- **Evidence to save**: Baseline dataset, command, environment and response distribution
- **Stable tracker ID**: `w38-measure-the-slowest-list-end`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W39

**Assignment**: Remove an N+1 query

- **Evidence to save**: Query counts at two different page sizes
- **Stable tracker ID**: `w39-remove-an-n-1-query`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W40

**Assignment**: Evaluate one database index and one cache policy

- **Evidence to save**: An invalidation test and read versus write cost comparison
- **Stable tracker ID**: `w40-evaluate-one-database-index`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W41

**Assignment**: Rerun the benchmark and explain variance

- **Evidence to save**: Before and after table including any regressions
- **Stable tracker ID**: `w41-rerun-the-benchmark-and-expl`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

## Linked Projects

- [Performance optimisation case study](../../projects/query-optimization-case-study/README.md) (`tested-implementation`)

## Completion Criterion

Mark `M12` complete only when every weekly evidence artifact above is saved and reproducible from a clean terminal session.

Navigation: [Previous: M11 Deployment and operations](../11-deployment-and-operations/README.md) | [Full Roadmap](../../ROADMAP.md) | [Next: M13 System design and depth](../13-system-design-and-depth/README.md)
