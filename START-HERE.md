# Start Here: Choose Your Route & Run Your First Check

Pick the track that matches where you are today. Every path uses the same booking domain so you never waste time relearning toy examples.

## 1. Five-Minute Diagnostic

Answer these five quick checks honestly:

1. Can you parse a CSV file in Python without external packages and return deterministic exit codes?
2. Can you explain the difference between HTTP `400`, `401`, `404`, `409`, and `422`?
3. Can you write a SQL `LEFT JOIN` that finds rooms with zero active bookings?
4. Can you run a test suite in a fresh virtual environment and inspect a `git diff`?
5. Can you explain why checking "is this slot available?" before `INSERT` fails under concurrency?

- **Missed #1 or never installed Python** -> Follow the [Beginner Route](#beginner-route) starting at [Week 01](roadmap/01-python-properly/README.md#w01).
- **Passed #1, missed #2–#5** -> Follow the [Python Developer Route](#python-developer-route) starting at [Milestone 04 (Databases & SQL)](roadmap/04-databases-and-sql/README.md) or [DRF vs FastAPI Comparison](examples/booking/COMPARISON.md).
- **Passed #1–#4 (coming from Java, Go, C#, or Node)** -> Follow the [12-Week Experienced Developer Route](roadmap/accelerated-12-week.md).
- **Preparing for interviews in the next two weeks** -> Follow the [14-Day Interview Sprint](roadmap/interview-sprint-14-day.md).

## 2. Your First Executable Result

Run this from the repository root (Python 3.10+ standard library only — no `pip` or Docker needed):

```bash
python3 examples/first-booking/check.py examples/first-booking/clean.csv
```

Expected output (exit code `0`):
```text
SUMMARY rows=3 unique=3 duplicates=0
```

Now run it with a duplicate booking:

```bash
python3 examples/first-booking/check.py examples/first-booking/sample.csv
```

Expected output (exit code `1`, signaling an intentional duplicate):
```text
DUPLICATE row=4 first=2 room=A slot=09
SUMMARY rows=4 unique=3 duplicates=1
```

Windows users can replace `python3` with `py -3`. Full walkthrough, trace table, and next exercise: [`examples/first-booking/README.md`](examples/first-booking/README.md).

## 3. Routes at a Glance

### Beginner Route
- **Start**: [Milestone 01: Python Properly](roadmap/01-python-properly/README.md)
- **First task**: Run `check.py`, trace the dictionary table, then complete the [`--group-by-room` exercise](examples/first-booking/exercise/README.md).
- **Track progress**: Copy [`PROGRESS.md`](PROGRESS.md) or use the browser-local checklist in [`docs/index.html`](docs/index.html).

### Python Developer Route
- **Start**: [DRF vs FastAPI Comparison](examples/booking/COMPARISON.md)
- **First task**: Inspect [`examples/booking/contract/CONTRACT.md`](examples/booking/contract/CONTRACT.md) and run the shared black-box test suite against both implementations.

### Experienced Backend Engineer Route (Java / Other Stacks)
- **Start**: [12-Week Experienced Developer Route](roadmap/accelerated-12-week.md)
- **Includes**: Explicit mappings from Maven to `pyproject.toml`, JUnit to `pytest`, Spring DI to FastAPI `Depends`, and JPA fetch strategies to Django `select_related` / `prefetch_related` — plus where each analogy breaks.

### Interview Candidate Route
- **Start**: [14-Day Interview Sprint](roadmap/interview-sprint-14-day.md) or [Interview Practice Index](interviews/README.md)
- **First question**: [Databases — Concurrency & Active Reservation Invariant](interviews/databases.md)
