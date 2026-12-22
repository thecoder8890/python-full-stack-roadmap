<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# M04: Databases and SQL (Phase 1)

- **Source timeline**: Weeks 9-12 (public weeks: W10, W11, W12)
- **Objective**: Model rooms, slots, users, and bookings relationally; enforce invariants in PostgreSQL and read EXPLAIN plans.
- **Prerequisites**: M03
- **Estimated effort**: 6–10 hours/week (setup time separate from practice)

## Why This Milestone Matters

Every exercise in M04 connects back to the shared room-booking domain so you can verify your work with real commands and tests without needing to watch video first.

## Weekly Assignments

### W10

**Assignment**: Model rooms, slots, users and bookings

- **Evidence to save**: Entity diagram with keys and invalid cases
- **Stable tracker ID**: `w10-model-rooms-slots-users-and`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W11

**Assignment**: Write 30 SQL exercises with seed data

- **Evidence to save**: Ten filters and joins, ten aggregates, five window queries and five transaction or constraint exercises
- **Stable tracker ID**: `w11-write-30-sql-exercises-with`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W12

**Assignment**: Inspect plans before and after one index

- **Evidence to save**: Two saved plans and a reason for retaining or dropping the index
- **Stable tracker ID**: `w12-inspect-plans-before-and-aft`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

## Linked Skills

- `skill-databases-relational-modelling-and-normalisation` (foundation): Relational modelling and normalisation — Normalize a repeated room description into a separate relation.
- `skill-databases-sql-joins-aggregates-subqueries-window-functio` (foundation): SQL (joins, aggregates, subqueries, window functions) — Return rooms with zero active reservations using an outer join.
- `skill-databases-postgresql-specifics-jsonb-indexes-constraints` (core): PostgreSQL specifics (JSONB, indexes, constraints) — Compare a typed column with JSONB for a frequently filtered field.
- `skill-databases-indexes-and-explain-plans` (core): Indexes and EXPLAIN plans — Identify scan type and estimated row count in a saved PostgreSQL plan.
- `skill-databases-transactions-acid-and-isolation` (core): Transactions, ACID and isolation — Use two independent transactions to demonstrate the booking invariant.
- `skill-databases-sqlalchemy-core-and-orm` (core): SQLAlchemy Core and ORM — Express the same restricted read in SQLAlchemy Core and ORM syntax.
- `skill-databases-alembic-migrations` (core): Alembic migrations — Apply an Alembic migration and compare the resulting schema with the model.
- `skill-databases-connection-pooling` (core): Connection pooling — Calculate a connection budget across workers and verify sessions close.
- `skill-databases-redis-for-caching-and-sessions` (core): Redis for caching and sessions — Document cache expiry and prove the database remains authoritative on a stale hit.

## Linked Projects

- [Booking system with availability logic](../../projects/booking-availability-system/README.md) (`tested-implementation`)

## Linked Interview Practice

- [Databases — `interview-databases-39`](../../interviews/databases.md#interview-databases-39)
- [Databases — `interview-databases-40`](../../interviews/databases.md#interview-databases-40)
- [Databases — `interview-databases-41`](../../interviews/databases.md#interview-databases-41)
- [Databases — `interview-databases-42`](../../interviews/databases.md#interview-databases-42)
- [Databases — `interview-databases-43`](../../interviews/databases.md#interview-databases-43)

## Completion Criterion

Mark `M04` complete only when every weekly evidence artifact above is saved and reproducible from a clean terminal session.

Navigation: [Previous: M03 Python at a professional level](../03-python-at-a-professional-level/README.md) | [Full Roadmap](../../ROADMAP.md) | [Next: M05 Django core](../05-django-core/README.md)
