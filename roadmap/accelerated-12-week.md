<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# 12-Week Experienced Developer Route

Designed for backend engineers coming from Java, Go, C#, or Node who already understand HTTP, SQL, and Git and want a focused route through Python idioms, Django/DRF, FastAPI, async boundaries, and PostgreSQL concurrency.

> **Scope & omissions**: This condensed route omits introductory CLI drills, optional frontend variants (HTMX/React/Tailwind), and the full three-project portfolio. It does not claim equivalent mastery to the 52-week route.

## Entry Diagnostic

Before starting Week 01, verify you can: (1) parse CSV in stdlib Python, (2) distinguish HTTP 400/401/404/409/422, (3) write a SQL `LEFT JOIN`, (4) run unit tests locally, and (5) read a `git diff`. If you miss any item, complete the corresponding week in [ROADMAP.md](../ROADMAP.md) first.

## Stack Analogies (and Where They Break)

| Java / Spring Concept | Python Equivalent | Where the Analogy Breaks |
| --- | --- | --- |
| Maven / Gradle (`pom.xml`) | `pyproject.toml` + `uv` or `venv` | Python relies on environment isolation rather than a single fat JAR; C-extension wheels vary by platform. |
| JUnit 5 | `pytest` / `unittest` | `pytest` uses function-scoped fixtures via parameter names rather than class annotations. |
| Spring Dependency Injection | FastAPI `Depends(...)` | FastAPI resolves dependencies per-request as a DAG with generator teardown, not a global singleton container. |
| JPA `FetchType.LAZY` / `JOIN FETCH` | Django `select_related` / `prefetch_related` | Django evaluates QuerySets lazily on iteration; `select_related` uses SQL JOINs (FK/O2O) while `prefetch_related` runs a second `IN` query (M2M/reverse FK). |

## 12-Week Schedule

| Accelerated Week | Reused Roadmap Weeks | Concrete Focus |
| --- | --- | --- |
| Week 01 | W01, W07, W08, W09 | Convert the duplicate checker into a typed, tested package. |
| Week 02 | W10, W11, W12 | Model reservations and prove the partial unique constraint in SQL. |
| Week 03 | W13, W14, W15, W16, W17 | Implement one authenticated Django booking workflow. |
| Week 04 | W18, W19, W20 | Freeze the shared API contract and run DRF black-box tests. |
| Week 05 | W21, W22, W23 | Port the workflow to FastAPI and document behavioral differences. |
| Week 06 | W24, W25, W26 | Build the accessible browser UI covering loading, conflict, and recovery states. |
| Week 07 | W27, W28, W29, W30 | Prove replay safety for a background confirmation task. |
| Week 08 | W31, W32, W33 | Review authorization boundaries and production-style settings. |
| Week 09 | W34, W35, W36, W37 | Run isolated containers and rehearse a local rollback. |
| Week 10 | W38, W39, W40, W41 | Measure baseline latency and eliminate an N+1 query. |
| Week 11 | W42, W43, W44, W45 | Defend one scaling decision and explicit cost model in an ADR. |
| Week 12 | W46, W47, W48, W49, W50, W51, W52 | Polish one flagship project and run a timed mock interview. |

Back to [Full Roadmap](../ROADMAP.md) | [DRF vs FastAPI Comparison](../examples/booking/COMPARISON.md)
