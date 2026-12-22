# Python Full Stack Roadmap

Build a booking app with Python, PostgreSQL, and a browser UI. Run the same requests against Django REST Framework and FastAPI, then compare validation, permissions, and database behavior.

- **New to Python?** [Write your first booking validator](examples/first-booking/README.md)
- **Know Python?** [Run both APIs against one test suite](examples/booking/COMPARISON.md)
- **Preparing for interviews?** [Explain why two people cannot reserve the same slot](interviews/databases.md)

## First Result (30 Seconds, Standard Library Only)

Run from the repository root — no `pip`, Docker, or database required:

```bash
python3 examples/first-booking/check.py examples/first-booking/clean.csv
```

Observed output (exit code `0`):
```text
SUMMARY rows=3 unique=3 duplicates=0
```

Next, run against `sample.csv` to see an intentional duplicate (exit code `1`):
```bash
python3 examples/first-booking/check.py examples/first-booking/sample.csv
```

Observed output:
```text
DUPLICATE row=4 first=2 room=A slot=09
SUMMARY rows=4 unique=3 duplicates=1
```

<details>
<summary>Windows command &amp; setup notes</summary>

```powershell
py -3 examples/first-booking/check.py examples/first-booking/clean.csv
```

Requires Python 3.10+. See [`START-HERE.md`](START-HERE.md) for a 5-minute diagnostic.

</details>

![Booking race condition: Alice receives 201 Created while Bob receives 409 slot_taken and refreshes availability](docs/assets/booking-race.svg)

## 1. Choose Your Route

| Reader | Starting Skill | First Task | Expected Output | Next Link |
| --- | --- | --- | --- | --- |
| **Beginner** | None / basic Python | Run `check.py` on `clean.csv` & `sample.csv` | Exit `0` then duplicate exit `1` | [Milestone 01: Python Properly](roadmap/01-python-properly/README.md) |
| **Python Developer** | Python scripts & functions | Inspect the shared API contract & run tests | Passing C01–C14 contract checks | [DRF vs FastAPI Comparison](examples/booking/COMPARISON.md) |
| **Experienced Backend (Java/Go/C#)** | HTTP, SQL, Git in another stack | Complete the 5-item diagnostic & Week 01 package | Typed CLI + stack analogy notes | [12-Week Experienced Route](roadmap/accelerated-12-week.md) |
| **Interview Candidate** | 1+ Python web framework | Answer the concurrent-booking race without notes | 4-point self-score + test run | [14-Day Interview Sprint](roadmap/interview-sprint-14-day.md) |

## 2. Try the Flagship Demo

Two independent backends ([Django REST Framework](examples/booking/drf/) and [FastAPI](examples/booking/fastapi/)) implement the exact same [booking API contract](examples/booking/contract/CONTRACT.md) against isolated databases, driven by one accessible browser UI ([`examples/booking/web/`](examples/booking/web/index.html)).

- **Single-backend & Docker setup, ports (`8000`, `8001`, `8080`), cleanup, and troubleshooting**: [`examples/booking/README.md`](examples/booking/README.md)
- **Database-level concurrency test (runs with stdlib SQLite today)**:
  ```bash
  python3 -m unittest examples.booking.contract.test_contract.DatabaseConcurrencyIntegrationTests -v
  ```
- **N+1 vs single JOIN query optimization demo**:
  ```bash
  python3 examples/booking/query_optimization_demo.py
  ```

## 3. View the Roadmap

```mermaid
flowchart LR
  P0["Phase 0: Python & Web (M01-M02)"] --> P1["Phase 1: Pro Python & SQL (M03-M04)"]
  P1 --> P2["Phase 2: Django & DRF (M05-M06)"]
  P2 --> P3["Phase 3: FastAPI & UI (M07-M08)"]
  P3 --> P4["Phase 4: Async & Security (M09-M10)"]
  P4 --> P5["Phase 5: Deploy & Perf (M11-M12)"]
  P5 --> P6["Phase 6: Design & Portfolio (M13-M14)"]
```

**Text equivalent**: 7 phases -> 14 milestones -> 52 unique weekly assignments ([`ROADMAP.md`](ROADMAP.md)) + personal checklist ([`PROGRESS.md`](PROGRESS.md)) + 99 skills with observable evidence tasks ([`skills/README.md`](skills/README.md)).

## 4. Pick a Project

All 30 projects are mapped in [`projects/README.md`](projects/README.md) (**6 tested implementations** in `examples/` and **24 unexecuted project briefs** with Given/When/Then test plans):

- **Beginner (`tested-implementation`)**: [CLI Booking Duplicate Checker](projects/cli-booking-checker/README.md) — strict CSV parsing, deterministic exit codes, and `--group-by-room` extension.
- **Intermediate (`tested-implementation`)**: [Booking Availability System (DRF + FastAPI)](projects/booking-availability-system/README.md) — partial unique index concurrency protection and shared C01–C14 contract tests.
- **Advanced (`tested-implementation`)**: [Query Optimization Case Study](projects/query-optimization-case-study/README.md) — proves N+1 (`1 + N` queries) vs single `JOIN` (`1` query) at two page sizes with identical payloads.

## 5. Compare Frameworks

Inspect matching implementations side by side in [`examples/booking/COMPARISON.md`](examples/booking/COMPARISON.md):
- **Validation**: [`drf/bookings/serializers.py`](examples/booking/drf/bookings/serializers.py) vs [`fastapi/app.py`](examples/booking/fastapi/app.py)
- **Database invariant**: [`drf/bookings/models.py`](examples/booking/drf/bookings/models.py) vs [`fastapi/db.py`](examples/booking/fastapi/db.py)
- **Transactions & conflict handling**: [`drf/bookings/views.py`](examples/booking/drf/bookings/views.py) vs [`fastapi/db.py`](examples/booking/fastapi/db.py)
- **Shared black-box tests**: [`examples/booking/contract/test_contract.py`](examples/booking/contract/test_contract.py)

## 6. Browse Resources

Generated from the single reviewed JSON data layer (`data/*.json`):
- **Interactive Static Finder**: [`docs/index.html`](docs/index.html) (run locally with `python3 -m http.server 8090 --directory docs`)
- **GitHub-native Markdown Indexes**: [`resources/README.md`](resources/README.md) (**361 canonical resources** across courses, YouTube, GitHub, books/docs, tools, labs, communities, and provider-owned Let's Code entries)
- **Employer Research Directory**: [`careers/README.md`](careers/README.md) (**139 canonical employer leads** — careers links only, never claiming active vacancies)

## 7. Practice an Interview

76 original interview prompts across 12 categories live in [`interviews/README.md`](interviews/README.md), alongside [Mock A (45-min coding)](interviews/mock-a-coding.md) and [Mock B (60-min system design)](interviews/mock-b-system-design.md).

**Sample question**: *A booking endpoint checks availability and then inserts a row. Two requests pass the check simultaneously. Explain the failure and the fix.*

<details>
<summary>Show spoken answer, follow-up &amp; exercise</summary>

- **Spoken answer**: Both requests read the same free slot before either writes. Enforce one active booking per slot in the database (`CREATE UNIQUE INDEX uq_active_booking_per_slot ON bookings(slot_id) WHERE cancelled_at IS NULL`), commit the winner, roll back the loser, translate that specific constraint violation to HTTP `409 slot_taken`, and refresh the UI.
- **Follow-up**: How does your answer change if bookings can cover arbitrary overlapping time ranges instead of fixed pre-created slots? *(Requires a PostgreSQL exclusion constraint with `tstzrange` and `btree_gist`.)*
- **Exercise**: Inspect test `C06` in [`examples/booking/contract/test_contract.py`](examples/booking/contract/test_contract.py).

</details>

## 8. Contribute

You can make a first contribution without installing Django, FastAPI, or Docker — see [`CONTRIBUTING.md`](CONTRIBUTING.md) for a walkthrough of editing `data/*.json`, regenerating Markdown, and running local checks.

## 9. Credits, Limitations & Broken Links

- Source audit, Let's Code (2026 edition) credits, and full 13-sheet coverage reconciliation: [`SOURCES.md`](SOURCES.md).
- External URLs are validated for safe HTTP/HTTPS schemes and deduplicated, while live reachability and pricing remain `unchecked` / `unknown` until verified. Report broken links using the issue template in `.github/ISSUE_TEMPLATE/broken-link.yml`.
- Star this roadmap to find your next project later.
