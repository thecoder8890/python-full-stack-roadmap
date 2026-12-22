<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# M06: Django REST Framework (Phase 2)

- **Source timeline**: Weeks 17-20 (public weeks: W18, W19, W20)
- **Objective**: Expose the shared booking API contract in DRF with normalized error shapes, object permissions, OpenAPI docs, and contract tests.
- **Prerequisites**: M05
- **Estimated effort**: 8–12 hours/week (setup time separate from practice)

## Why This Milestone Matters

Every exercise in M06 connects back to the shared room-booking domain so you can verify your work with real commands and tests without needing to watch video first.

## Weekly Assignments

### W18

**Assignment**: Expose serializers and list endpoints in DRF

- **Evidence to save**: Example responses matching the agreed schema
- **Stable tracker ID**: `w18-expose-serializers-and-list`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W19

**Assignment**: Implement authenticated booking and cancellation

- **Evidence to save**: Tests for success, conflict and denied access
- **Stable tracker ID**: `w19-implement-authenticated-book`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W20

**Assignment**: Write OpenAPI examples and reusable contract tests

- **Evidence to save**: A client can complete the flow using the documented contract
- **Stable tracker ID**: `w20-write-openapi-examples-and-r`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

## Linked Skills

- `skill-api-design-rest-design-resources-versioning-idempotency` (foundation): REST design (resources, versioning, idempotency) — Choose resource names and describe a compatible field addition.
- `skill-api-design-pagination-filtering-and-sorting` (core): Pagination, filtering and sorting — Sort tied timestamps deterministically and verify pages do not overlap on a fixed dataset.
- `skill-api-design-error-contracts-and-status-semantics` (core): Error contracts and status semantics — Return the same error shape for equivalent failures in both frameworks.
- `skill-api-design-openapi-and-documentation` (core): OpenAPI and documentation — Validate representative requests and responses against the published schema.
- `skill-api-design-webhooks-and-third-party-integration` (core): Webhooks and third-party integration — Replay a synthetic webhook and confirm a single business effect.

## Linked Projects

- [REST API with DRF: full CRUD and relationships](../../projects/drf-booking-api/README.md) (`tested-implementation`)

## Linked Interview Practice

- [DRF — `interview-drf-29`](../../interviews/drf.md#interview-drf-29)
- [DRF — `interview-drf-30`](../../interviews/drf.md#interview-drf-30)
- [DRF — `interview-drf-31`](../../interviews/drf.md#interview-drf-31)
- [DRF — `interview-drf-32`](../../interviews/drf.md#interview-drf-32)
- [DRF — `interview-drf-33`](../../interviews/drf.md#interview-drf-33)

## Completion Criterion

Mark `M06` complete only when every weekly evidence artifact above is saved and reproducible from a clean terminal session.

Navigation: [Previous: M05 Django core](../05-django-core/README.md) | [Full Roadmap](../../ROADMAP.md) | [Next: M07 FastAPI and async](../07-fastapi-and-async/README.md)
