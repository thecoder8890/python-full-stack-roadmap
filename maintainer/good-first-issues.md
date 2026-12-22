# Good First Issue Drafts (Gitignored — Owner Review Only)

Copy any issue below onto GitHub with labels `good first issue` and `help wanted`.

1. **Verify DRF Booking Backend Against PostgreSQL in Docker** (`examples/booking/infra/docker-compose.yml`) — run migrations, confirm `GET /slots` returns `200`, and verify C01–C14 against `/drf`.
2. **Run and Report the Playwright UI Test Suite** (`examples/booking/web/test_ui_playwright.py`) — verify loading, `201` booking, `409 slot_taken` refresh, and `/fastapi` -> `/drf` session reset.
3. **Live Link Review — Batch 2** (`data/resources.json`) — verify the next 20 core resources (M04–M10), update `review_status` and `checked_on`, and run `make check-all`.
4. **Execute `examples/booking/benchmark.py` Against PostgreSQL** — run 3 trials against `/drf` and `/fastapi` and share the Markdown table with hardware/Python details.
5. **Windows `py -3` Walkthrough Verification** (`examples/first-booking/README.md`) — run `py -3 -m doctest -v examples/first-booking/check.py` and report any shell/encoding friction.
