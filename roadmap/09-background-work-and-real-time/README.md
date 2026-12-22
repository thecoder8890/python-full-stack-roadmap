<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# M09: Background work and real-time (Phase 4)

- **Source timeline**: Weeks 26-30 (public weeks: W27, W28, W29, W30)
- **Objective**: Offload post-commit booking notifications to idempotent workers, add scheduled reports, and converge live updates across tabs.
- **Prerequisites**: M07, M08
- **Estimated effort**: 8–12 hours/week (setup time separate from practice)

## Why This Milestone Matters

Every exercise in M09 connects back to the shared room-booking domain so you can verify your work with real commands and tests without needing to watch video first.

## Weekly Assignments

### W27

**Assignment**: Move a confirmation task to a worker

- **Evidence to save**: A committed booking triggers one local notification
- **Stable tracker ID**: `w27-move-a-confirmation-task-to`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W28

**Assignment**: Make repeated jobs safe and add retry limits

- **Evidence to save**: Replaying an event produces one observable result
- **Stable tracker ID**: `w28-make-repeated-jobs-safe-and`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W29

**Assignment**: Create a scheduled occupancy report

- **Evidence to save**: A fixed time window gives reproducible totals
- **Stable tracker ID**: `w29-create-a-scheduled-occupancy`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W30

**Assignment**: Add a live update or polling fallback

- **Evidence to save**: Two tabs converge after a reservation and a reconnect
- **Stable tracker ID**: `w30-add-a-live-update-or-polling`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

## Linked Skills

- `skill-async-jobs-celery-workers-brokers-and-results` (core): Celery workers, brokers and results — Trace a local task from enqueue through acknowledgment and result recording.
- `skill-async-jobs-task-retries-idempotency-and-dead-letters` (core): Task retries, idempotency and dead letters — Retry a transient task and show how a stable event ID prevents repeats.
- `skill-async-jobs-scheduled-tasks-celery-beat-cron` (core): Scheduled tasks (Celery Beat, cron) — Run a report twice for one date and verify a single final result.
- `skill-async-jobs-websockets-and-real-time-channels-fastapi-ws` (advanced): WebSockets and real-time (Channels, FastAPI WS) — Reconnect a notification client and fetch changes missed while offline.

## Linked Projects

- [Background job pipeline with Celery](../../projects/celery-report-pipeline/README.md) (`brief`)
- [Real-time chat or notifications](../../projects/realtime-booking-notifications/README.md) (`brief`)

## Linked Interview Practice

- [Async &amp; Jobs — `interview-async-jobs-53`](../../interviews/async-jobs.md#interview-async-jobs-53)
- [Async &amp; Jobs — `interview-async-jobs-54`](../../interviews/async-jobs.md#interview-async-jobs-54)
- [Async &amp; Jobs — `interview-async-jobs-55`](../../interviews/async-jobs.md#interview-async-jobs-55)
- [Async &amp; Jobs — `interview-async-jobs-56`](../../interviews/async-jobs.md#interview-async-jobs-56)

## Completion Criterion

Mark `M09` complete only when every weekly evidence artifact above is saved and reproducible from a clean terminal session.

Navigation: [Previous: M08 Frontend enough to ship](../08-frontend-enough-to-ship/README.md) | [Full Roadmap](../../ROADMAP.md) | [Next: M10 Security and quality](../10-security-and-quality/README.md)
