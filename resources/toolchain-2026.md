# Modern Python Developer Toolchain (2026)

Modern Python full-stack teams have converged on fast, Rust-backed tooling unified around `pyproject.toml`. Adopt these defaults once you understand standard-library fundamentals.

## Core Toolchain

| Role | Default Tool | Command | Replaces / Compares To |
| --- | --- | --- | --- |
| **Env, Python & packages** | `uv` | `uv init`, `uv add`, `uv run` | `pip`, `venv`, `pip-tools`, `pipx`, `pyenv` |
| **Linting & formatting** | `ruff` | `ruff check --fix`, `ruff format` | `flake8`, `black`, `isort`, `pyupgrade` |
| **Type checking (fast)** | `ty` | `uvx ty check` | `mypy`, `pyright` |
| **Type checking (mature)** | `pyright` | `pyright` | `mypy` (VS Code/Pylance parity) |
| **Dependency auditing** | `pip-audit` | `uvx pip-audit -r requirements.txt` | Manual CVE checks (PyPI & OSV) |
| **Typed AI agent SDK** | `pydantic-ai` | `uv add pydantic-ai` | Unstructured LLM wrapper scripts |
| **MCP servers & clients** | `fastmcp` | `uv add fastmcp` | Hand-rolled JSON-RPC/MCP boilerplate |

## When to Stick With the Standard Library

Do **not** add third-party packages just to feel modern. Reach for the standard library first when:
- Writing zero-dependency single scripts (`argparse`, `pathlib`, `json`, `csv`, `sqlite3`, `dataclasses`, `unittest`, `logging`).
- Learning Phase 0–1 fundamentals (`venv` + `pip` first so you understand virtual environments and `sys.path`).
- Building small internal CLIs or batch jobs with no LLM/MCP boundary.

Back to [Curated Resources](README.md)
