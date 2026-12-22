<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# M13: System design and depth (Phase 6)

- **Source timeline**: Weeks 41-45 (public weeks: W42, W43, W44, W45)
- **Objective**: Estimate single-service capacity, design for 10x load, map dependency failures, and write an ADR with explicit cost assumptions.
- **Prerequisites**: M12
- **Estimated effort**: 6–10 hours/week (setup time separate from practice)

## Why This Milestone Matters

Every exercise in M13 connects back to the shared room-booking domain so you can verify your work with real commands and tests without needing to watch video first.

## Weekly Assignments

### W42

**Assignment**: Draw the single-service architecture and estimate capacity

- **Evidence to save**: Request rate assumptions, bottleneck and uncertainty
- **Stable tracker ID**: `w42-draw-the-single-service-arch`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W43

**Assignment**: Design for ten times the load

- **Evidence to save**: A scaling decision tied to an observed or stated limit
- **Stable tracker ID**: `w43-design-for-ten-times-the-loa`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W44

**Assignment**: Compare failure handling and consistency choices

- **Evidence to save**: A failure matrix covering database, worker and cache outages
- **Stable tracker ID**: `w44-compare-failure-handling-and`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W45

**Assignment**: Write an architecture decision record and a cost model

- **Evidence to save**: One chosen approach, two alternatives and explicit cost assumptions
- **Stable tracker ID**: `w45-write-an-architecture-decisi`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

## Linked Skills

- `skill-architecture-separation-of-concerns-and-layering` (core): Separation of concerns and layering — Move the booking invariant out of the view and test it at the service boundary.
- `skill-architecture-system-design-fundamentals` (core): System design fundamentals — Draw request flow and identify the source of truth for availability.
- `skill-architecture-scaling-statelessness-caching-queues` (core): Scaling: statelessness, caching, queues — Explain what happens to session state when switching application replicas.
- `skill-architecture-monolith-versus-services` (core): Monolith versus services — Justify keeping or separating a worker using deployment and failure needs.
- `skill-architecture-multi-tenancy-and-data-isolation` (advanced): Multi-tenancy and data isolation — Test the same business identifier in two tenants without cross-tenant results.

## Linked Projects

- [Multi-tenant SaaS starter](../../projects/multi-tenant-booking-saas/README.md) (`brief`)
- [Zero-downtime migration on a large table](../../projects/zero-downtime-migration/README.md) (`brief`)

## Linked Interview Practice

- [Architecture — `interview-architecture-69`](../../interviews/architecture.md#interview-architecture-69)
- [Architecture — `interview-architecture-70`](../../interviews/architecture.md#interview-architecture-70)
- [Architecture — `interview-architecture-71`](../../interviews/architecture.md#interview-architecture-71)
- [Architecture — `interview-architecture-72`](../../interviews/architecture.md#interview-architecture-72)
- [Architecture — `interview-architecture-73`](../../interviews/architecture.md#interview-architecture-73)

## Completion Criterion

Mark `M13` complete only when every weekly evidence artifact above is saved and reproducible from a clean terminal session.

Navigation: [Previous: M12 Performance](../12-performance/README.md) | [Full Roadmap](../../ROADMAP.md) | [Next: M14 Portfolio and applying](../14-portfolio-and-applying/README.md)
