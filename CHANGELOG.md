# Changelog

All notable changes to this repository are documented here.

## Unreleased (Initial Local Build)

- **Data Pipeline & Audit**: Audited all 14 sheets (785 source rows, 566 hyperlink cells, 500 distinct exact targets) into a reconciled public JSON layer (`data/*.json`) with 361 canonical resources and 139 canonical employer leads, keeping raw imports private.
- **First Working Exercise**: Added standard-library `examples/first-booking/check.py`, fixtures, unit tests, and `--group-by-room` exercise solution.
- **Flagship Booking App**: Added shared API contract (`CONTRACT.md`), side-by-side DRF and FastAPI implementations, shared black-box contract suite (`C01-C14`), two-connection concurrency test, N+1 query optimization demo, accessible browser UI, and Docker Compose/Nginx config.
- **Curriculum, Skills, Projects & Interviews**: Generated 7 phases / 14 milestones / 52 unique weekly assignments, 12-week experienced route, 14-day interview sprint, 99 skills with evidence tasks, 30 project briefs (6 tested implementations + 24 briefs), and 76 interview prompts with Mock A and Mock B.
- **Static Resource Finder & Automation**: Added `docs/` static finder with shareable filter URLs and validated browser-local progress export/import, plus GitHub Actions CI, link checker, and contribution templates.
