<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# M14: Portfolio and applying (Phase 6)

- **Source timeline**: Weeks 45-52 (public weeks: W46, W47, W48, W49, W50, W51, W52)
- **Objective**: Ship three verifiable portfolio artifacts, publish honest technical writing, practice timed interviews, and close remaining gaps.
- **Prerequisites**: M13
- **Estimated effort**: 6–10 hours/week (setup time separate from practice)

## Why This Milestone Matters

Every exercise in M14 connects back to the shared room-booking domain so you can verify your work with real commands and tests without needing to watch video first.

## Weekly Assignments

### W46

**Assignment**: Select three portfolio artifacts and remove stale setup steps

- **Evidence to save**: Clean setup checks for each artifact
- **Stable tracker ID**: `w46-select-three-portfolio-artif`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W47

**Assignment**: Draft a technical post on duplicate reservations

- **Evidence to save**: Reproducible example and a test readers can run
- **Stable tracker ID**: `w47-draft-a-technical-post-on-du`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W48

**Assignment**: Draft a framework comparison article

- **Evidence to save**: Side-by-side files and measured or qualified claims
- **Stable tracker ID**: `w48-draft-a-framework-comparison`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W49

**Assignment**: Prepare a small upstream contribution locally

- **Evidence to save**: A focused diff and a draft PR description without submitting it
- **Stable tracker ID**: `w49-prepare-a-small-upstream-con`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W50

**Assignment**: Practice a coding interview and a system design interview

- **Evidence to save**: Timed answers, rubric scores and two gaps
- **Stable tracker ID**: `w50-practice-a-coding-interview`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W51

**Assignment**: Rehearse a 15-minute portfolio explanation

- **Evidence to save**: A demo outline with fallback screenshots or a tested transcript
- **Stable tracker ID**: `w51-rehearse-a-15-minute-portfol`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W52

**Assignment**: Repeat the entry diagnostic and plan further practice

- **Evidence to save**: Evidence links for three projects and an optional application tracker
- **Stable tracker ID**: `w52-repeat-the-entry-diagnostic`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

## Linked Skills

- `skill-operations-logging-and-structured-logs` (core): Logging and structured logs — Follow a request ID across components and inspect logs for private fields.
- `skill-operations-error-tracking-sentry` (core): Error tracking (Sentry) — Capture a synthetic application error with a local test sink.
- `skill-operations-performance-profiling-django-debug-toolbar-py` (core): Performance profiling (django-debug-toolbar, py-spy) — Locate the most expensive step in one measured request.
- `skill-operations-monitoring-and-alerting` (core): Monitoring and alerting — Define an actionable alert with a time window and recovery condition.
- `skill-practice-git-workflow-and-code-review` (foundation): Git workflow and code review — Write a focused review comment with a failing test and proposed fix.
- `skill-practice-reading-and-debugging-unfamiliar-code` (core): Reading and debugging unfamiliar code — Trace an unfamiliar endpoint from route to persistence and reproduce a bug.
- `skill-practice-documentation-and-readmes` (core): Documentation and READMEs — Have a fresh checkout follow the documented example without hidden setup.
- `skill-practice-dsa-fundamentals-in-python` (core): DSA fundamentals in Python — Compare dictionary lookup with a linear scan for duplicate detection.
- `skill-practice-estimating-and-scoping-work` (core): Estimating and scoping work — Split a feature into independently testable increments and state assumptions.

## Linked Projects

- [Open-source contribution to a Python project](../../projects/open-source-pr-practice/README.md) (`brief`)
- [Clone of a product you actually use](../../projects/original-room-scheduler/README.md) (`brief`)

## Linked Interview Practice

- [Practice — `interview-practice-77`](../../interviews/practice.md#interview-practice-77)
- [Practice — `interview-practice-78`](../../interviews/practice.md#interview-practice-78)
- [Practice — `interview-practice-79`](../../interviews/practice.md#interview-practice-79)
- [Practice — `interview-practice-80`](../../interviews/practice.md#interview-practice-80)

## Completion Criterion

Mark `M14` complete only when every weekly evidence artifact above is saved and reproducible from a clean terminal session.

Navigation: [Previous: M13 System design and depth](../13-system-design-and-depth/README.md) | [Full Roadmap](../../ROADMAP.md) | [Portfolio & Projects](../../projects/README.md)
