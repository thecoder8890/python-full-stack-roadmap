# Contributing to Python Full Stack Roadmap

Thank you for helping improve this roadmap. Contributors do **not** need the private source spreadsheet, Docker, or a paid account to edit content, regenerate docs, and run tests.

## Local Commands (Zero Third-Party Packages Required)

| Action | macOS / Linux | Windows |
| --- | --- | --- |
| Validate `data/*.json` | `python3 scripts/validate_data.py` | `py -3 scripts/validate_data.py` |
| Regenerate Markdown & finder catalog | `python3 scripts/generate_docs.py` | `py -3 scripts/generate_docs.py` |
| Check for generated drift | `python3 scripts/generate_docs.py --check` | `py -3 scripts/generate_docs.py --check` |
| Verify internal links & anchors | `python3 scripts/check_links.py` | `py -3 scripts/check_links.py` |
| Run unit & regression tests | `python3 -m unittest discover -s tests -v` | `py -3 -m unittest discover -s tests -v` |
| Run first-booking CLI tests | `python3 -m unittest discover -s examples/first-booking -v` | `py -3 -m unittest discover -s examples/first-booking -v` |
| Start static resource finder | `python3 -m http.server 8090 --directory docs` | `py -3 -m http.server 8090 --directory docs` |

## Example First Contribution (Adding or Updating One Resource)

1. Edit `data/resources.json` (never hand-edit generated Markdown files marked with `<!-- Generated from data/*.json ... -->`).
2. Add or update an entry following `schemas/catalog.schema.json`:
   ```json
   {
     "id": "course-example-official",
     "kind": "course",
     "kinds": ["course"],
     "title": "Official Python Tutorial",
     "provider": "Python Software Foundation",
     "url": "https://docs.python.org/3/tutorial/",
     "topics": ["python"],
     "level": "beginner",
     "cost": "free",
     "certificate": "none",
     "format": "Docs",
     "reason": "Use chapters 3-5 to practice lists, dicts, and functions before building the CSV checker.",
     "milestones": ["M01"],
     "contexts": [{"sheet": "Free Courses", "kind": "course", "title_in_sheet": "Official Python Tutorial", "category": "Python", "use_case": "Core syntax"}],
     "provider_owned": false,
     "core_sequence": true,
     "review_status": "reviewed",
     "checked_on": "2026-12-22"
   }
   ```
3. Run:
   ```bash
   python3 scripts/validate_data.py
   python3 scripts/generate_docs.py
   python3 scripts/check_links.py
   python3 -m unittest discover -s tests -v
   ```
4. Inspect `git diff` and include your verification command output in your pull request.

## Review & Rejection Criteria

We reject:
- Duplicate canonical URLs (merge contexts into the existing entry instead).
- Referral/affiliate links, tracking query parameters, or unsafe URL schemes.
- Unverifiable marketing claims, paid-only resources labeled `free`, or copied third-party lessons.
- Raw private spreadsheets, credentials, or personal applicant data.
