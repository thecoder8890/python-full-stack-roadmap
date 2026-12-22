# AGENTS.md

Rules for AI coding agents and human contributors working in
`python-full-stack-roadmap`.

## Source of Truth & Generated Files

1. **Never edit generated files directly.** Any file starting with
   `<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->`
   must not be hand-edited.
2. **Make changes in `data/*.json`**, then regenerate docs:
   ```bash
   python3 scripts/generate_docs.py
   ```
3. Verify zero drift before finishing:
   ```bash
   python3 scripts/generate_docs.py --check
   ```

## Forbidden Commits

Never stage, commit, or push:
- `*.xlsx`
- `private/`
- `maintainer/`

## Required Checks Before Opening a PR

```bash
make check-all
```
(Runs `validate`, `check-drift`, `links`, `doctest`, first-booking tests,
R01–R15 regression tests, database concurrency proof, and N+1 query demo.)

## Working Conventions

- Target Python 3.10+ and follow `pyproject.toml` (`ruff`, `mypy`, `pytest`).
- Never invent URLs, credentials, or unmeasured performance numbers.
- Keep `APP_ENV=production` safeguards intact on demo auth/reset routes.
