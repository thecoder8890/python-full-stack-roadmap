<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Python Full Stack Roadmap (7 Phases, 14 Milestones, 52 Weeks)

Build one booking domain end to end: start with a standard-library CSV checker, model rooms and slots in PostgreSQL, build the same API in Django REST Framework and FastAPI, connect an accessible browser UI, and ship with tests and observability.

> **Timeline note**: 52 weeks is a flexible estimate, not a guarantee. Shared boundary weeks in the source timeline (e.g., Weeks 1-4 and 4-6) represent transitions: close the earlier milestone and preview the next. The public checklist assigns 52 unique week numbers (W01-W52).

## Alternate Routes

- [Start Here (5-minute diagnostic & first command)](START-HERE.md)
- [12-Week Experienced Developer Route](roadmap/accelerated-12-week.md) (for Java/Go/C#/Node backend engineers)
- [14-Day Interview Sprint](roadmap/interview-sprint-14-day.md) (timed drills + two full mocks)
- [Personal Progress Checklist](PROGRESS.md)

## Learning Path Overview

```mermaid
flowchart LR
  P0["Phase 0: Python & Web (M01-M02)"] --> P1["Phase 1: Pro Python & SQL (M03-M04)"]
  P1 --> P2["Phase 2: Django & DRF (M05-M06)"]
  P2 --> P3["Phase 3: FastAPI & UI (M07-M08)"]
  P3 --> P4["Phase 4: Async & Security (M09-M10)"]
  P4 --> P5["Phase 5: Deploy & Perf (M11-M12)"]
  P5 --> P6["Phase 6: Design & Portfolio (M13-M14)"]
```

**Accessible text sequence**: Phase 0 (M01–M02: Python & Web) -> Phase 1 (M03–M04: Pro Python & SQL) -> Phase 2 (M05–M06: Django & DRF) -> Phase 3 (M07–M08: FastAPI & Frontend) -> Phase 4 (M09–M10: Background Work & Security) -> Phase 5 (M11–M12: Deployment & Performance) -> Phase 6 (M13–M14: System Design & Portfolio).

## Milestones Crosswalk

| ID | Phase | Source Timeline | Public Weeks | Milestone | Guide |
| --- | --- | --- | --- | --- | --- |
| M01 | Phase 0 | Weeks 1-4 | W01–W04 | Python properly | [Open](roadmap/01-python-properly/README.md) |
| M02 | Phase 0 | Weeks 4-6 | W05–W06 | The web and your tools | [Open](roadmap/02-the-web-and-your-tools/README.md) |
| M03 | Phase 1 | Weeks 6-9 | W07–W09 | Python at a professional level | [Open](roadmap/03-python-at-a-professional-level/README.md) |
| M04 | Phase 1 | Weeks 9-12 | W10–W12 | Databases and SQL | [Open](roadmap/04-databases-and-sql/README.md) |
| M05 | Phase 2 | Weeks 12-17 | W13–W17 | Django core | [Open](roadmap/05-django-core/README.md) |
| M06 | Phase 2 | Weeks 17-20 | W18–W20 | Django REST Framework | [Open](roadmap/06-django-rest-framework/README.md) |
| M07 | Phase 3 | Weeks 20-23 | W21–W23 | FastAPI and async | [Open](roadmap/07-fastapi-and-async/README.md) |
| M08 | Phase 3 | Weeks 23-26 | W24–W26 | Frontend enough to ship | [Open](roadmap/08-frontend-enough-to-ship/README.md) |
| M09 | Phase 4 | Weeks 26-30 | W27–W30 | Background work and real-time | [Open](roadmap/09-background-work-and-real-time/README.md) |
| M10 | Phase 4 | Weeks 30-33 | W31–W33 | Security and quality | [Open](roadmap/10-security-and-quality/README.md) |
| M11 | Phase 5 | Weeks 33-37 | W34–W37 | Deployment and operations | [Open](roadmap/11-deployment-and-operations/README.md) |
| M12 | Phase 5 | Weeks 37-41 | W38–W41 | Performance | [Open](roadmap/12-performance/README.md) |
| M13 | Phase 6 | Weeks 41-45 | W42–W45 | System design and depth | [Open](roadmap/13-system-design-and-depth/README.md) |
| M14 | Phase 6 | Weeks 45-52 | W46–W52 | Portfolio and applying | [Open](roadmap/14-portfolio-and-applying/README.md) |

## Catch-Up Advice

If you miss a week, do not binge videos to catch up. Run the prior week's verification command, complete only the core exercise for the missed week, skip optional branches (Flask/React/HTMX), and resume on the next milestone.
