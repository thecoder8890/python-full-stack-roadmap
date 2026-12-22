#!/usr/bin/env python3
"""Deterministic, atomic documentation and static-finder catalog generator.

Reads ONLY from `data/*.json` (never requires the private `.xlsx` workbook).
Renders all generated files into a temporary directory first, compares against
existing files (supporting `--check` for CI drift detection), and atomically
replaces owned generated files only after full rendering succeeds (R10).
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import shutil
import sys
import tempfile
from collections import defaultdict
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
GENERATED_HEADER = "<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->\n\n"


def md_escape(text: str) -> str:
    """Escape pipes, angle brackets, and ampersands for safe Markdown table cells (R07)."""
    s = str(text or "")
    s = s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = s.replace("|", "\\|").replace("\n", " ").replace("\r", " ")
    return " ".join(s.split())


def load_data(repo_root: Path) -> dict[str, Any]:
    data_dir = repo_root / "data"
    return {
        "coverage": json.loads((data_dir / "coverage.json").read_text(encoding="utf-8")),
        "roadmap": json.loads((data_dir / "roadmap.json").read_text(encoding="utf-8")),
        "skills": json.loads((data_dir / "skills.json").read_text(encoding="utf-8"))["items"],
        "projects": json.loads((data_dir / "projects.json").read_text(encoding="utf-8"))["items"],
        "interviews": json.loads((data_dir / "interviews.json").read_text(encoding="utf-8"))["items"],
        "resources": json.loads((data_dir / "resources.json").read_text(encoding="utf-8"))["items"],
        "companies": json.loads((data_dir / "companies.json").read_text(encoding="utf-8"))["items"],
    }


def render_all(data: dict[str, Any]) -> dict[str, str]:
    """Return mapping of relative POSIX path -> exact file content."""
    files: dict[str, str] = {}

    roadmap = data["roadmap"]
    milestones = roadmap["milestones"]
    weeks = roadmap["weeks"]
    skills = data["skills"]
    projects = data["projects"]
    interviews = data["interviews"]
    resources = data["resources"]
    companies = data["companies"]
    coverage = data["coverage"]

    ms_by_id = {m["id"]: m for m in milestones}
    proj_by_id = {p["id"]: p for p in projects}
    skills_by_ms: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for s in skills:
        for mid in s["milestones"]:
            skills_by_ms[mid].append(s)
    interviews_by_ms: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for iv in interviews:
        interviews_by_ms[iv["milestone_id"]].append(iv)

    # 1. ROADMAP.md
    rm_lines = [
        GENERATED_HEADER + "# Python Full Stack Roadmap (7 Phases, 14 Milestones, 52 Weeks)",
        "",
        "Build one booking domain end to end: start with a standard-library CSV checker, model rooms and slots in PostgreSQL, build the same API in Django REST Framework and FastAPI, connect an accessible browser UI, and ship with tests and observability.",
        "",
        f"> **Timeline note**: 52 weeks is a flexible estimate, not a guarantee. {roadmap['editorial_convention']}",
        "",
        "## Alternate Routes",
        "",
        "- [Start Here (5-minute diagnostic & first command)](START-HERE.md)",
        "- [12-Week Experienced Developer Route](roadmap/accelerated-12-week.md) (for Java/Go/C#/Node backend engineers)",
        "- [14-Day Interview Sprint](roadmap/interview-sprint-14-day.md) (timed drills + two full mocks)",
        "- [Personal Progress Checklist](PROGRESS.md)",
        "",
        "## Learning Path Overview",
        "",
        "```mermaid",
        "flowchart LR",
        '  P0["Phase 0: Python & Web (M01-M02)"] --> P1["Phase 1: Pro Python & SQL (M03-M04)"]',
        '  P1 --> P2["Phase 2: Django & DRF (M05-M06)"]',
        '  P2 --> P3["Phase 3: FastAPI & UI (M07-M08)"]',
        '  P3 --> P4["Phase 4: Async & Security (M09-M10)"]',
        '  P4 --> P5["Phase 5: Deploy & Perf (M11-M12)"]',
        '  P5 --> P6["Phase 6: Design & Portfolio (M13-M14)"]',
        "```",
        "",
        "**Accessible text sequence**: Phase 0 (M01–M02: Python & Web) -> Phase 1 (M03–M04: Pro Python & SQL) -> Phase 2 (M05–M06: Django & DRF) -> Phase 3 (M07–M08: FastAPI & Frontend) -> Phase 4 (M09–M10: Background Work & Security) -> Phase 5 (M11–M12: Deployment & Performance) -> Phase 6 (M13–M14: System Design & Portfolio).",
        "",
        "## Milestones Crosswalk",
        "",
        "| ID | Phase | Source Timeline | Public Weeks | Milestone | Guide |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for m in milestones:
        w_range = f"{m['week_ids'][0]}–{m['week_ids'][-1]}"
        rm_lines.append(
            f"| {m['id']} | {m['phase']} | {m['source_timeline']} | {w_range} | {md_escape(m['theme'])} | [Open](roadmap/{m['slug']}/README.md) |"
        )
    rm_lines += [
        "",
        "## Catch-Up Advice",
        "",
        "If you miss a week, do not binge videos to catch up. Run the prior week's verification command, complete only the core exercise for the missed week, skip optional branches (Flask/React/HTMX), and resume on the next milestone.",
    ]
    files["ROADMAP.md"] = "\n".join(rm_lines) + "\n"
    files["roadmap/README.md"] = files["ROADMAP.md"].replace("](roadmap/", "](").replace("](START-HERE.md)", "](../START-HERE.md)").replace("](PROGRESS.md)", "](../PROGRESS.md)")

    # 2. PROGRESS.md (52 unique weeks)
    prog_lines = [
        GENERATED_HEADER + "# Personal Progress Tracker (52 Unique Weeks)",
        "",
        "Copy this checklist or use the browser-local tracker in [`docs/index.html`](docs/index.html) (supports JSON export/import by stable task ID).",
        "",
        "| Done | Week | Milestone | Assignment | Evidence to Save | Stable ID |",
        "| :---: | --- | --- | --- | --- | --- |",
    ]
    for w in weeks:
        ms = ms_by_id[w["milestone_id"]]
        prog_lines.append(
            f"| [ ] | [{w['id']}](roadmap/{ms['slug']}/README.md#{w['id'].lower()}) | {w['milestone_id']} | {md_escape(w['assignment'])} | {md_escape(w['evidence'])} | `{w['task_id']}` |"
        )
    files["PROGRESS.md"] = "\n".join(prog_lines) + "\n"

    # 3. 14 Milestone Guides
    for idx, m in enumerate(milestones):
        prev_link = f"[Previous: {milestones[idx - 1]['id']} {milestones[idx - 1]['theme']}](../{milestones[idx - 1]['slug']}/README.md)" if idx > 0 else "[Start Here](../../START-HERE.md)"
        next_link = f"[Next: {milestones[idx + 1]['id']} {milestones[idx + 1]['theme']}](../{milestones[idx + 1]['slug']}/README.md)" if idx + 1 < len(milestones) else "[Portfolio & Projects](../../projects/README.md)"

        lines = [
            GENERATED_HEADER + f"# {m['id']}: {m['theme']} ({m['phase']})",
            "",
            f"- **Source timeline**: {m['source_timeline']} (public weeks: {', '.join(m['week_ids'])})",
            f"- **Objective**: {m['objective']}",
            f"- **Prerequisites**: {', '.join(m['prerequisites'])}",
            f"- **Estimated effort**: {m['estimated_effort']} (setup time separate from practice)",
            "",
            "## Why This Milestone Matters",
            "",
            f"Every exercise in {m['id']} connects back to the shared room-booking domain so you can verify your work with real commands and tests without needing to watch video first.",
            "",
            "## Weekly Assignments",
            "",
        ]
        for w in m["weeks"]:
            lines += [
                f"### {w['id']}",
                "",
                f"**Assignment**: {w['assignment']}",
                "",
                f"- **Evidence to save**: {w['evidence']}",
                f"- **Stable tracker ID**: `{w['task_id']}`",
                "- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).",
                "- **Verification command**:",
                "  ```bash",
                "  python3 -m unittest discover -s tests -v" if m["id"] != "M01" else "  python3 examples/first-booking/check.py examples/first-booking/clean.csv",
                "  ```",
                "- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.",
                "",
            ]

        ms_skills = skills_by_ms.get(m["id"], [])
        if ms_skills:
            lines += ["## Linked Skills", ""]
            for s in ms_skills[:12]:
                lines.append(f"- `{s['id']}` ({s['level']}): {md_escape(s['title'])} — {md_escape(s['evidence_task'])}")
            lines.append("")

        ms_projs = [proj_by_id[pid] for pid in m["project_ids"] if pid in proj_by_id]
        if ms_projs:
            lines += ["## Linked Projects", ""]
            for p in ms_projs:
                lines.append(f"- [{md_escape(p['title'])}](../../projects/{p['slug']}/README.md) (`{p['status']}`)")
            lines.append("")

        ms_ivs = interviews_by_ms.get(m["id"], [])
        if ms_ivs:
            lines += ["## Linked Interview Practice", ""]
            for iv in ms_ivs[:5]:
                lines.append(f"- [{md_escape(iv['category'])} — `{iv['id']}`](../../interviews/{iv['category_slug']}.md#{iv['id']})")
            lines.append("")

        lines += [
            "## Completion Criterion",
            "",
            f"Mark `{m['id']}` complete only when every weekly evidence artifact above is saved and reproducible from a clean terminal session.",
            "",
            f"Navigation: {prev_link} | [Full Roadmap](../../ROADMAP.md) | {next_link}",
        ]
        files[f"roadmap/{m['slug']}/README.md"] = "\n".join(lines) + "\n"

    # 4. Accelerated 12-Week Route
    acc_lines = [
        GENERATED_HEADER + "# 12-Week Experienced Developer Route",
        "",
        "Designed for backend engineers coming from Java, Go, C#, or Node who already understand HTTP, SQL, and Git and want a focused route through Python idioms, Django/DRF, FastAPI, async boundaries, and PostgreSQL concurrency.",
        "",
        "> **Scope & omissions**: This condensed route omits introductory CLI drills, optional frontend variants (HTMX/React/Tailwind), and the full three-project portfolio. It does not claim equivalent mastery to the 52-week route.",
        "",
        "## Entry Diagnostic",
        "",
        "Before starting Week 01, verify you can: (1) parse CSV in stdlib Python, (2) distinguish HTTP 400/401/404/409/422, (3) write a SQL `LEFT JOIN`, (4) run unit tests locally, and (5) read a `git diff`. If you miss any item, complete the corresponding week in [ROADMAP.md](../ROADMAP.md) first.",
        "",
        "## Stack Analogies (and Where They Break)",
        "",
        "| Java / Spring Concept | Python Equivalent | Where the Analogy Breaks |",
        "| --- | --- | --- |",
        "| Maven / Gradle (`pom.xml`) | `pyproject.toml` + `uv` or `venv` | Python relies on environment isolation rather than a single fat JAR; C-extension wheels vary by platform. |",
        "| JUnit 5 | `pytest` / `unittest` | `pytest` uses function-scoped fixtures via parameter names rather than class annotations. |",
        "| Spring Dependency Injection | FastAPI `Depends(...)` | FastAPI resolves dependencies per-request as a DAG with generator teardown, not a global singleton container. |",
        "| JPA `FetchType.LAZY` / `JOIN FETCH` | Django `select_related` / `prefetch_related` | Django evaluates QuerySets lazily on iteration; `select_related` uses SQL JOINs (FK/O2O) while `prefetch_related` runs a second `IN` query (M2M/reverse FK). |",
        "",
        "## 12-Week Schedule",
        "",
        "| Accelerated Week | Reused Roadmap Weeks | Concrete Focus |",
        "| --- | --- | --- |",
    ]
    for item in roadmap["accelerated_12_week"]:
        acc_lines.append(f"| {item['week']} | {', '.join(item['maps_to'])} | {md_escape(item['focus'])} |")
    acc_lines += ["", "Back to [Full Roadmap](../ROADMAP.md) | [DRF vs FastAPI Comparison](../examples/booking/COMPARISON.md)"]
    files["roadmap/accelerated-12-week.md"] = "\n".join(acc_lines) + "\n"

    # 5. 14-Day Interview Sprint
    spr_lines = [
        GENERATED_HEADER + "# 14-Day Interview Sprint",
        "",
        "Assumes familiarity with at least one Python web framework. This sprint focuses on high-signal backend failure modes and does not claim to cover every interview question.",
        "",
        "**Daily protocol**: Pick 3 questions from the day's category, answer out loud without notes, compare against the explanation, complete the practical exercise, and record your weakest point. Repeat missed questions two days later.",
        "",
        "| Day | Topic | Daily Practical Exercise |",
        "| --- | --- | --- |",
    ]
    for item in roadmap["interview_sprint_14_day"]:
        spr_lines.append(f"| {item['day']} | {md_escape(item['topic'])} | {md_escape(item['exercise'])} |")
    spr_lines += ["", "Continue to [All 76 Interview Prompts](../interviews/README.md) | [Mock A (Coding)](../interviews/mock-a-coding.md) | [Mock B (System Design)](../interviews/mock-b-system-design.md)"]
    files["roadmap/interview-sprint-14-day.md"] = "\n".join(spr_lines) + "\n"

    # 6. Skills Index (all 99 skills)
    by_level = defaultdict(int)
    by_cat: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for s in skills:
        by_level[s["level"]] += 1
        by_cat[s["category"]].append(s)

    sk_lines = [
        GENERATED_HEADER + f"# Python Full Stack Skills Matrix ({len(skills)} Skills)",
        "",
        f"Preserves the source classifications: **{by_level['foundation']} Foundation**, **{by_level['core']} Core**, and **{by_level['advanced']} Advanced** skills. Reading a tutorial alone does not earn completion credit—each skill requires an observable evidence task.",
        "",
        "> **Optional branches**: Flask, React, HTMX/Alpine, and Tailwind/Bootstrap skills are marked *(Optional branch)* so beginners can focus on the core Python + Django/DRF + FastAPI + PostgreSQL path first.",
        "",
    ]
    for cat, items in by_cat.items():
        sk_lines += [
            f"## {md_escape(cat)}",
            "",
            "| ID | Level | Skill | Observable Evidence Task | Milestone |",
            "| --- | --- | --- | --- | --- |",
        ]
        for s in items:
            branch = " *(Optional branch)*" if s.get("optional_branch") else ""
            mid = s["milestones"][0]
            ms = ms_by_id[mid]
            sk_lines.append(
                f"| `{s['id']}` | {s['level'].title()} | {md_escape(s['title'])}{branch} | {md_escape(s['evidence_task'])} | [{mid}](../roadmap/{ms['slug']}/README.md) |"
            )
        sk_lines.append("")
    files["skills/README.md"] = "\n".join(sk_lines) + "\n"

    # 7. Projects Index & 30 Briefs
    p_levels = defaultdict(int)
    p_status = defaultdict(int)
    for p in projects:
        p_levels[p["level"]] += 1
        p_status[p["status"]] += 1

    pr_lines = [
        GENERATED_HEADER + f"# Portfolio Projects ({len(projects)} Projects)",
        "",
        f"Distribution: **{p_levels['beginner']} Beginner**, **{p_levels['intermediate']} Intermediate**, **{p_levels['advanced']} Advanced**.",
        "",
        f"- **Tested implementations in this repo**: `{p_status['tested-implementation']}` (runnable code + automated tests)",
        f"- **Structured project briefs**: `{p_status['brief']}` (unexecuted specifications with Given/When/Then test plans — never counted as completed apps)",
        "",
        "## Scoring Rubric (0–2 per dimension)",
        "",
        "Score **Correctness**, **Testing**, **Usability**, **Reproducibility**, and **Engineering Judgment** from `0` (missing/contradicted) to `1` (happy path only) to `2` (inspectable evidence + explained limitation). A high total never overrides a known data leak, data loss, or broken setup.",
        "",
        "| Project | Level | Status | Week | Brief |",
        "| --- | --- | --- | --- | --- |",
    ]
    for p in projects:
        pr_lines.append(
            f"| {md_escape(p['title'])} | {p['level'].title()} | `{p['status']}` | {p['week_ref']} | [Open]({p['slug']}/README.md) |"
        )
    files["projects/README.md"] = "\n".join(pr_lines) + "\n"

    for p in projects:
        mid = p["milestones"][0]
        ms = ms_by_id[mid]
        status_note = (
            "This project has runnable code and automated tests in `examples/`."
            if p["status"] == "tested-implementation"
            else "This is an **unexecuted project brief**. Implement it yourself using the Given/When/Then acceptance plan below."
        )
        plines = [
            GENERATED_HEADER + f"# {p['title']}",
            "",
            f"- **Stable ID**: `{p['id']}`",
            f"- **Level**: {p['level'].title()}",
            f"- **Status**: `{p['status']}` — {status_note}",
            f"- **Linked weekly task**: [{p['week_ref']} ({ms['id']} {ms['theme']})](../../roadmap/{ms['slug']}/README.md#{p['week_ref'].lower()})",
            f"- **Suggested stack**: {md_escape(p['stack'])}",
            "",
            "## User Problem & Smallest Useful MVP",
            "",
            f"Build a focused, testable implementation of **{p['title']}** anchored to the repository's room-booking or developer-workflow domain. Keep third-party payment, email, or cloud integrations behind local fakes or test mode so reviewers can run your project without paid accounts.",
            "",
            "## Acceptance Scenario (Given / When / Then)",
            "",
            f"> {p['acceptance_scenario']}",
            "",
            f"- **Verification state**: {'Automated test suite included in `examples/`.' if p['status'] == 'tested-implementation' else 'Unexecuted test design — implement this assertion before claiming completion.'}",
            "",
            "## Required Failure Cases & Test Plan",
            "",
            "1. Reject invalid or missing inputs with deterministic error messages and status/exit codes.",
            "2. Prevent cross-user data leakage or broken referential integrity on unauthorized or conflicting requests.",
            "3. Verify clean startup, idempotent seed/setup, and repeatable teardown without deleting unrelated user data.",
            "",
            "## Honest Portfolio Bullet Template",
            "",
            f"- *{p['honest_portfolio_bullet']}*",
            "",
            "*(Only add latency, throughput, or percentage numbers after recording a reproducible benchmark with hardware, dataset size, and concurrency disclosed.)*",
            "",
            "Back to [All Projects](../README.md)",
        ]
        files[f"projects/{p['slug']}/README.md"] = "\n".join(plines) + "\n"

    # 8. Interviews Index, 12 Category Pages, Mock A & Mock B
    iv_by_cat: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for iv in interviews:
        iv_by_cat[iv["category"]].append(iv)

    iv_index = [
        GENERATED_HEADER + f"# Interview Practice ({len(interviews)} Questions across {len(iv_by_cat)} Categories)",
        "",
        "Every prompt includes a concise spoken answer, deeper reasoning, a common wrong answer, a follow-up question, and a practical exercise. Answers are collapsed so you can practice out loud first.",
        "",
        "## Timed Mock Interviews",
        "",
        "- [Mock A: 45-Minute Coding Interview (CSV Duplicate Detection)](mock-a-coding.md)",
        "- [Mock B: 60-Minute System Design Interview (Room Booking Service)](mock-b-system-design.md)",
        "- [14-Day Interview Sprint](../roadmap/interview-sprint-14-day.md)",
        "",
        "## Categories",
        "",
        "| Category | Questions | Page |",
        "| --- | ---: | --- |",
    ]
    for cat, items in iv_by_cat.items():
        cslug = items[0]["category_slug"]
        iv_index.append(f"| {md_escape(cat)} | {len(items)} | [Practice {md_escape(cat)}]({cslug}.md) |")
    files["interviews/README.md"] = "\n".join(iv_index) + "\n"

    for cat, items in iv_by_cat.items():
        cslug = items[0]["category_slug"]
        clines = [
            GENERATED_HEADER + f"# {cat} Interview Practice ({len(items)} Questions)",
            "",
            f"Back to [Interview Index](README.md) | [14-Day Sprint](../roadmap/interview-sprint-14-day.md)",
            "",
        ]
        for iv in items:
            clines += [
                f"## {iv['id']}",
                "",
                f"- **Difficulty**: {iv['difficulty'].title()} | **Milestone**: `{iv['milestone_id']}`",
                "",
                f"**Question**: {iv['question']}",
                "",
                f"**Follow-up**: {iv['follow_up']}",
                "",
                "<details>",
                "<summary>Show answer, common mistake, exercise & scoring</summary>",
                "",
                f"**Spoken answer (30–60s)**: {iv['spoken_answer']}",
                "",
                f"**Deeper reasoning**: {iv['deeper_answer']}",
                "",
                f"**Common wrong answer**: {iv['common_mistake']}",
                "",
                f"**Practical exercise**: {iv['practice_task']}",
                "",
                f"**Scoring guide**: {iv['scoring_guide']}",
                "",
                "</details>",
                "",
            ]
        files[f"interviews/{cslug}.md"] = "\n".join(clines) + "\n"

    files["interviews/mock-a-coding.md"] = (
        GENERATED_HEADER
        + "# Mock A: 45-Minute Coding Interview\n\n"
        "## Timing & Structure\n\n"
        "1. **0–5 min**: Clarify CSV booking duplicate requirements (encoding, header, leading zeros, exit codes).\n"
        "2. **5–20 min**: Implement duplicate detection using a dictionary mapping `(room, slot)` -> first physical line.\n"
        "3. **20–30 min**: Write edge-case tests (BOM, CRLF, header-only, empty file, blank line, malformed row).\n"
        "4. **30–40 min**: Discuss memory growth ($O(U)$ distinct keys) and streaming tradeoffs.\n"
        "5. **40–45 min**: Summarize invariants and why a process-local dict cannot coordinate two web servers.\n\n"
        "## Scoring Rubric (0–3 per dimension)\n\n"
        "| Dimension | 0 | 1 | 2 | 3 |\n"
        "| --- | --- | --- | --- | --- |\n"
        "| Requirement clarity | Jumps to code | Asks 1 question | Clarifies edge cases & exit codes | Defines deterministic contract up front |\n"
        "| Correctness | Fails happy path | Happy path only | Handles duplicates & malformed input | Strict CSV parsing + clean error separation |\n"
        "| Test coverage | No tests | 1 manual run | Clean + duplicate + invalid tests | Parametrized edge cases including BOM/CRLF |\n"
        "| Explanation | Cannot explain | Describes syntax | Explains time/space complexity | Connects limits to DB concurrency invariant |\n\n"
        "<details>\n<summary>Reference Answer Key</summary>\n\n"
        "Compare your implementation against [`examples/first-booking/check.py`](../examples/first-booking/check.py) and [`examples/first-booking/test_check.py`](../examples/first-booking/test_check.py).\n\n"
        "</details>\n"
    )

    files["interviews/mock-b-system-design.md"] = (
        GENERATED_HEADER
        + "# Mock B: 60-Minute System Design Interview\n\n"
        "## Timing & Structure\n\n"
        "1. **0–5 min**: Scope fixed 30-minute UTC slots vs arbitrary time ranges.\n"
        "2. **5–15 min**: Relational schema (`rooms`, `slots`, `bookings` with `cancelled_at`).\n"
        "3. **15–25 min**: REST API contract (`GET /slots`, `POST /bookings`, `DELETE /bookings/{id}`, normalized errors).\n"
        "4. **25–40 min**: Concurrency invariant — PostgreSQL partial unique index on `(slot_id) WHERE cancelled_at IS NULL`, rollback behavior, 409 conflict.\n"
        "5. **40–50 min**: Operational failures — DB down, worker crash before ack, stale cache hit.\n"
        "6. **50–60 min**: Trade-offs — DRF vs FastAPI, monolith vs worker separation, explicit capacity assumptions.\n\n"
        "## Scoring Rubric (0–3 per stage)\n\n"
        "- **0**: No answer or fundamentally incorrect.\n"
        "- **1**: Identifies the right concept.\n"
        "- **2**: Applies it correctly to the booking domain.\n"
        "- **3**: Supplies concrete evidence (SQL constraint, test, or failure mode) and states an explicit limitation.\n\n"
        "For your lowest-scoring stage, complete the matching contract test in [`examples/booking/contract/CONTRACT.md`](../examples/booking/contract/CONTRACT.md).\n"
    )

    # 9. Resources Indexes
    kind_meta = [
        ("course", "courses.md", "Free Courses & Tutorials", "Separate free access, free audit, paid certificates, and unknown status. Review status is `unchecked` until verified live."),
        ("video", "youtube.md", "YouTube Courses & Playlists", "Direct video and playlist links preserved intact with video/playlist query parameters."),
        ("github", "github.md", "GitHub Resources", "Inspect the README, tests, and directory structure first; never judge solely by star count."),
        ("book_doc", "books-docs.md", "Books & Official Documentation", "Official references, books, and engineering blogs. Link your reading directly to a weekly exercise."),
        ("tool", "tools.md", "Tools & Libraries", "Organized by problem solved. Prefer the Python standard library until a dependency clearly reduces risk."),
        ("practice_lab", "practice-labs.md", "Practice & Labs", "Mapped to milestones. Use local fixtures or SQLite/Docker alternatives when hosted tiers require a card."),
        ("community", "communities.md", "Communities, Newsletters & Events", "When asking for help, always include Python version, minimal reproducible snippet, and exact traceback."),
        ("lets_code_resource", "lets-code.md", "Let's Code Resources (Provider-Owned)", "Reviewed separately from the core learning sequence. Pricing, sign-up requirements, and availability are marked `unknown` until verified."),
    ]

    res_idx_lines = [
        GENERATED_HEADER + f"# Curated Resources ({len(resources)} Canonical Destinations)",
        "",
        "Prefer the interactive [Static Resource Finder](../docs/index.html) for filtering by topic, level, type, and cost, or browse the GitHub-native indexes below.",
        "",
        "> **Review disclosure**: External links are normalized and checked for safe HTTP/HTTPS schemes, but live external reachability and pricing are marked `unchecked` / `unknown` until independently verified.",
        "",
        "| Category | Entries | Page |",
        "| --- | ---: | --- |",
    ]
    for kind, fname, title, desc in kind_meta:
        subset = [r for r in resources if kind in r.get("kinds", [r["kind"]])]
        res_idx_lines.append(f"| {title} | {len(subset)} | [Open]({fname}) |")

        rlines = [
            GENERATED_HEADER + f"# {title} ({len(subset)} Entries)",
            "",
            desc,
            "",
        ]
        if kind == "tool":
            rlines += [
                "## Key Stack Comparisons",
                "",
                "- **pip vs uv**: `pip` + `venv` ships with Python and works everywhere; `uv` provides much faster dependency resolution and lockfile workflows when installed.",
                "- **Django vs Flask vs FastAPI**: Django gives batteries-included ORM, migrations, admin, and auth; Flask gives minimal WSGI control; FastAPI gives Pydantic validation and native ASGI async endpoints. See our [DRF vs FastAPI Comparison](../examples/booking/COMPARISON.md).",
                "",
            ]
        rlines += [
            "| Title | Provider | Level | Cost | Review | Milestones | Notes |",
            "| --- | --- | --- | --- | --- | --- | --- |",
        ]
        for r in subset:
            link_cell = f"[{md_escape(r['title'])}]({r['url']})"
            rlines.append(
                f"| {link_cell} | {md_escape(r['provider'])} | {r['level']} | {r['cost']} | {r['review_status']} | {', '.join(r['milestones'])} | {md_escape(r['reason'])} |"
            )
        files[f"resources/{fname}"] = "\n".join(rlines) + "\n"

    files["resources/README.md"] = "\n".join(res_idx_lines) + "\n"

    # 10. Careers Directory ("Companies to research") + blank tracker CSV
    car_lines = [
        GENERATED_HEADER + f"# Companies to Research ({len(companies)} Canonical Employer Leads)",
        "",
        "> **Important**: A careers page link does **not** establish an active vacancy, remote eligibility, or early-career hiring. Treat every entry below as a starting point for your own employer research.",
        "",
        "Track your own applications privately using the blank template in [`application-tracker.csv`](application-tracker.csv) (keep personal applicant details out of public commits).",
        "",
        "| Company | Category | Region / Hubs | Python Focus Note | Status | Careers Page |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for c in companies:
        alias_note = f" (also: {', '.join(c['aliases'])})" if c.get("aliases") else ""
        car_lines.append(
            f"| {md_escape(c['name'] + alias_note)} | {md_escape(c['category'])} | {md_escape(c['region'])} | {md_escape(c['python_focus_note'])} | `{c['hiring_status']}` | [Careers]({c['url']}) |"
        )
    files["careers/README.md"] = "\n".join(car_lines) + "\n"

    csv_buf = io.StringIO()
    writer = csv.writer(csv_buf, lineterminator="\n")
    writer.writerow(["company", "role", "location_or_remote", "date_applied", "source_url", "stage", "next_step", "notes"])
    files["careers/application-tracker.csv"] = csv_buf.getvalue()

    # 11. SOURCES.md
    t = coverage["totals"]
    src_lines = [
        GENERATED_HEADER + "# Sources, Credits & Public Coverage Report",
        "",
        "## Credits & Provenance",
        "",
        f"- **Source workbook**: *Python FullStack Resource Kit ({coverage['source_edition']} edition)* by **Avinash Singh / Let's Code**.",
        "- **Original teaching material**: All code examples (`examples/`), weekly exercises, observable skill tasks, Given/When/Then project acceptance criteria, interview answers/mocks, and documentation tooling in this repository are original.",
        "- **Private boundary**: The raw Excel spreadsheet and row-level extraction ledger remain gitignored and are not redistributed.",
        "- **External link review**: Links are validated for safe HTTP/HTTPS schemes and deduplicated canonically, while live reachability and pricing remain `unchecked` / `unknown` until verified.",
        "",
        "## Public Aggregate Coverage Reconciliation",
        "",
        f"- **Source rows audited**: `{t['source_rows']}` across `{coverage['content_sheets']}` content sheets (+ `Read Me`)",
        f"- **Hyperlink cells**: `{t['hyperlink_cells']}` (`{t['exact_targets']}` distinct exact targets before normalization)",
        f"- **Dispositions**: `{t['accepted_rows']}` accepted + `{t['merged_rows']}` merged + `{t['held_rows']}` held + `{t['excluded_rows']}` excluded = `{t['source_rows']}` (100% reconciled)",
        f"- **Canonical link-backed entries**: `{t['canonical_resources']}` resources + `{t['canonical_companies']}` employer research leads = `{t['canonical_resources'] + t['canonical_companies']}`",
        "",
        "| Sheet | Source Rows | Accepted | Merged | Held | Excluded | Hyperlinks | Published |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for s in coverage["by_sheet"]:
        src_lines.append(
            f"| {s['sheet']} | {s['source_rows']} | {s['accepted']} | {s['merged']} | {s['held']} | {s['excluded']} | {s['hyperlink_cells']} | {s['published_records']} |"
        )
    files["SOURCES.md"] = "\n".join(src_lines) + "\n"

    # 12. Static Finder Catalog JSON (docs/data/catalog.json)
    finder_payload = {
        "schema_version": 1,
        "counts": t,
        "resources": [
            {
                "id": r["id"],
                "title": r["title"],
                "provider": r["provider"],
                "kind": r["kind"],
                "kinds": r.get("kinds", [r["kind"]]),
                "level": r["level"],
                "cost": r["cost"],
                "certificate": r["certificate"],
                "topics": r["topics"],
                "milestones": r["milestones"],
                "reason": r["reason"],
                "url": r["url"],
                "review_status": r["review_status"],
                "core_sequence": r.get("core_sequence", True),
            }
            for r in resources
        ],
        "tasks": [
            {
                "id": w["task_id"],
                "week": w["id"],
                "milestone": w["milestone_id"],
                "title": f"{w['id']}: {w['assignment']}",
                "evidence": w["evidence"],
            }
            for w in weeks
        ],
    }
    files["docs/data/catalog.json"] = json.dumps(finder_payload, indent=2, ensure_ascii=False) + "\n"

    return files


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate Markdown docs and static finder catalog from data/*.json.")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="Repository root.")
    parser.add_argument("--check", action="store_true", help="Fail if generated files differ from disk (CI drift check).")
    args = parser.parse_args(argv)

    data = load_data(args.root)
    rendered = render_all(data)

    # Render into temporary directory first (atomic staging, R10)
    with tempfile.TemporaryDirectory() as tmp_dir:
        tmp_root = Path(tmp_dir)
        for rel_path, content in rendered.items():
            dest = tmp_root / rel_path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(content, encoding="utf-8")

        drifted: list[str] = []
        for rel_path, content in sorted(rendered.items()):
            target = args.root / rel_path
            existing = target.read_text(encoding="utf-8") if target.is_file() else None
            if existing != content:
                drifted.append(rel_path)

        if args.check:
            if drifted:
                print(f"DRIFT DETECTED in {len(drifted)} file(s):", file=sys.stderr)
                for p in drifted[:20]:
                    print(f"  - {p}", file=sys.stderr)
                return 1
            print(f"NO DRIFT: All {len(rendered)} generated files match data/*.json.")
            return 0

        for rel_path in drifted:
            src = tmp_root / rel_path
            dst = args.root / rel_path
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)

    print(f"GENERATE OK: {len(rendered)} files verified, {len(drifted)} updated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
