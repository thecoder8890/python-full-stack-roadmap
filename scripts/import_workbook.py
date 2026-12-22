#!/usr/bin/env python3
"""Workbook auditor and deterministic importer for Python Full Stack Roadmap.

Opens the supplied Excel workbook with read-only intent (`data_only=False`,
`keep_links=False`), never executes cell content or formulas, and produces:
  - Private audit ledger (`private/source_ledger.json`) and report (`private/import_report.md`)
  - Public reviewed JSON files under `data/` (no raw workbook required downstream)

Also supports `--workbook <path>` and `--output-root <dir>` for synthetic
regression fixtures (R01-R15).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

import openpyxl

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_WORKBOOK = REPO_ROOT / "Python FullStack Resource Kit 2026_ Lets Code.xlsx"
SOURCE_EDITION = "2026"
SCHEMA_VERSION = 1

EXPECTED_SHEETS = [
    "Read Me",
    "Skills Matrix",
    "Roadmap",
    "Free Courses",
    "YouTube",
    "GitHub Resources",
    "Books & Docs",
    "Tools & Libraries",
    "Projects",
    "Practice & Labs",
    "Interview Prep",
    "Communities",
    "Companies Hiring",
    "Lets Code Resources",
]

LINK_SHEET_KIND = {
    "Free Courses": "course",
    "YouTube": "video",
    "GitHub Resources": "github",
    "Books & Docs": "book_doc",
    "Tools & Libraries": "tool",
    "Practice & Labs": "practice_lab",
    "Communities": "community",
    "Lets Code Resources": "lets_code_resource",
    "Companies Hiring": "company_lead",
}

TRACKING_PARAMS = {
    "utm_source",
    "utm_medium",
    "utm_campaign",
    "utm_term",
    "utm_content",
    "fbclid",
    "gclid",
    "mc_cid",
    "mc_eid",
}


def slugify(value: str, max_len: int = 56) -> str:
    text = value.lower().strip()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    text = re.sub(r"-{2,}", "-", text).strip("-")
    if not text:
        text = "item"
    return text[:max_len].rstrip("-")


def fingerprint_row(sheet: str, row_num: int, values: list[Any], links: list[str | None]) -> str:
    payload = json.dumps({"s": sheet, "r": row_num, "v": values, "l": links}, sort_keys=True, default=str)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]


def validate_and_normalize_url(raw_url: str) -> tuple[str | None, str | None]:
    """Validate HTTP/HTTPS URL, reject credentials/unsafe schemes, strip safe tracking params."""
    candidate = raw_url.strip()
    if not candidate:
        return None, "empty_url"
    parsed = urlparse(candidate)
    scheme = parsed.scheme.lower()
    if scheme not in {"http", "https"}:
        return None, f"unsafe_scheme:{scheme or 'none'}"
    if not parsed.netloc:
        return None, "missing_host"
    if parsed.username or parsed.password or "@" in parsed.netloc:
        return None, "embedded_credentials"

    # Preserve meaningful query params (video IDs, playlist IDs, etc.), strip known tracking params.
    if parsed.query:
        kept = [(k, v) for k, v in parse_qsl(parsed.query, keep_blank_values=True) if k.lower() not in TRACKING_PARAMS]
        clean_query = urlencode(kept)
    else:
        clean_query = ""

    normalized = urlunparse(
        (
            scheme,
            parsed.netloc.lower(),
            parsed.path,
            parsed.params,
            clean_query,
            parsed.fragment,
        )
    )
    return normalized, None


def normalize_level(raw: str | None) -> str:
    if not raw:
        return "unknown"
    low = str(raw).strip().lower()
    if "foundation" in low:
        return "foundation"
    if "core" in low:
        return "core"
    if "beginner" in low or "intro" in low:
        return "beginner"
    if "intermediate" in low:
        return "intermediate"
    if "advanced" in low or "senior" in low:
        return "advanced"
    if "all" in low or "any" in low:
        return "all"
    return "unknown"


def normalize_cost(raw: str | None) -> str:
    """Keep unknown pricing separate from confirmed free resources (R11)."""
    if raw is None or not str(raw).strip():
        return "unknown"
    low = str(raw).strip().lower()
    if "unknown" in low or "?" in low:
        return "unknown"
    if "audit" in low:
        return "free_audit"
    if "tier" in low or "freemium" in low or "limited" in low or "paid" in low:
        if "free" in low:
            return "free_tier"
        return "paid"
    if low in {"free", "yes", "100% free", "open source", "oss"} or low.startswith("free"):
        return "free"
    return "unknown"


def normalize_certificate(raw: str | None) -> str:
    if raw is None or not str(raw).strip():
        return "unknown"
    low = str(raw).strip().lower()
    if "paid" in low or "upgrade" in low:
        return "paid"
    if low in {"yes", "free", "included"} or low.startswith("free"):
        return "free"
    if low in {"no", "none", "n/a", "-"}:
        return "none"
    return "unknown"


def infer_topics(text: str) -> list[str]:
    low = text.lower()
    mapping = [
        ("python", ["python", "pytest", "pydantic", "mypy", "ruff", "uv", "pip"]),
        ("django", ["django", "orm", "jinja"]),
        ("drf", ["drf", "django rest", "rest framework", "serializer"]),
        ("fastapi", ["fastapi", "uvicorn", "starlette", "asgi"]),
        ("flask", ["flask", "werkzeug"]),
        ("databases", ["sql", "postgres", "postgresql", "redis", "alembic", "sqlalchemy", "database", "index"]),
        ("frontend", ["html", "css", "javascript", "react", "htmx", "alpine", "tailwind", "bootstrap"]),
        ("async", ["async", "asyncio", "celery", "websocket", "channels", "worker", "queue"]),
        ("security", ["security", "owasp", "auth", "jwt", "csrf", "xss", "secret", "oauth"]),
        ("deployment", ["docker", "nginx", "gunicorn", "deploy", "ci/cd", "github actions", "kubernetes", "aws", "railway", "render", "fly.io", "sentry", "observability"]),
        ("testing", ["test", "pytest", "mock", "tdd"]),
        ("system-design", ["system design", "architecture", "scal", "multi-tenant", "monolith", "microservice"]),
        ("career", ["interview", "resume", "portfolio", "career", "hiring", "community", "newsletter", "podcast", "conference"]),
    ]
    topics = [tag for tag, kws in mapping if any(kw in low for kw in kws)]
    return topics or ["python"]


def infer_milestones(topics: list[str]) -> list[str]:
    t2m = {
        "python": "M01",
        "django": "M05",
        "drf": "M06",
        "fastapi": "M07",
        "flask": "M07",
        "databases": "M04",
        "frontend": "M08",
        "async": "M09",
        "security": "M10",
        "deployment": "M11",
        "testing": "M03",
        "system-design": "M13",
        "career": "M14",
    }
    found = sorted({t2m[t] for t in topics if t in t2m})
    return found or ["M01"]


def is_formula_or_blank_row(values: list[Any], links: list[str | None]) -> bool:
    non_empty = [v for v in values if v is not None and str(v).strip() != ""]
    if not non_empty and not any(links):
        return True
    # Reject summary formula rows (R06)
    if all(isinstance(v, str) and v.strip().startswith("=") for v in non_empty) and not any(links):
        return True
    first = str(values[0]).strip().upper() if values and values[0] is not None else ""
    if first.startswith("TOTAL") and any(isinstance(v, str) and v.strip().startswith("=") for v in non_empty):
        return True
    return False


def audit_and_import(workbook_path: Path, output_root: Path, include_authored: bool = True) -> dict[str, Any]:
    wb = openpyxl.load_workbook(workbook_path, data_only=False, keep_links=False)
    sheet_names = list(wb.sheetnames)

    ledger: list[dict[str, Any]] = []
    sheet_stats: dict[str, dict[str, Any]] = {}

    canonical_resources: dict[str, dict[str, Any]] = {}  # normalized_url -> resource
    canonical_companies: dict[str, dict[str, Any]] = {}  # normalized_url -> company
    used_ids: set[str] = set()

    raw_skills: list[dict[str, Any]] = []
    raw_roadmap: list[dict[str, Any]] = []
    raw_projects: list[dict[str, Any]] = []
    raw_interviews: list[dict[str, Any]] = []

    exact_targets_all: set[str] = set()
    total_hl_cells = 0

    def make_unique_id(prefix: str, base_title: str) -> str:
        base = f"{prefix}-{slugify(base_title)}"
        candidate = base
        counter = 2
        while candidate in used_ids:
            candidate = f"{base}-{counter}"
            counter += 1
        used_ids.add(candidate)
        return candidate

    for name in sheet_names:
        if name == "Read Me":
            continue
        ws = wb[name]
        headers = [ws.cell(4, c).value for c in range(1, ws.max_column + 1)]
        while headers and headers[-1] is None:
            headers.pop()
        ncols = len(headers)

        stats = {
            "sheet": name,
            "headers": headers,
            "source_rows": 0,
            "accepted": 0,
            "merged": 0,
            "held": 0,
            "excluded": 0,
            "hyperlink_cells": 0,
            "published_records": 0,
        }

        for r in range(5, ws.max_row + 1):
            vals = [ws.cell(r, c).value for c in range(1, ncols + 1)]
            hls = [ws.cell(r, c).hyperlink.target if ws.cell(r, c).hyperlink else None for c in range(1, ncols + 1)]
            if is_formula_or_blank_row(vals, hls):
                continue

            stats["source_rows"] += 1
            fp = fingerprint_row(name, r, vals, hls)
            row_dict = {headers[i]: (str(vals[i]).strip() if vals[i] is not None else "") for i in range(ncols)}

            if name in LINK_SHEET_KIND:
                kind = LINK_SHEET_KIND[name]
                # Find hyperlink column (last column usually, or first column with hyperlink/URL)
                hl_target = None
                visible_url = ""
                for idx in range(ncols):
                    if hls[idx]:
                        hl_target = str(hls[idx]).strip()
                        visible_url = str(vals[idx]).strip() if vals[idx] is not None else ""
                        stats["hyperlink_cells"] += 1
                        total_hl_cells += 1
                        exact_targets_all.add(hl_target)
                        break
                if hl_target is None:
                    # Check if last column looks like a URL without Excel hyperlink object
                    last_val = str(vals[-1]).strip() if vals and vals[-1] is not None else ""
                    if "://" in last_val or last_val.lower().startswith(("javascript:", "data:", "mailto:", "file:")):
                        hl_target = last_val
                        visible_url = last_val

                title = (
                    row_dict.get("Course")
                    or row_dict.get("Title")
                    or row_dict.get("Repo")
                    or row_dict.get("Tool")
                    or row_dict.get("Resource")
                    or row_dict.get("Name")
                    or row_dict.get("Company")
                    or f"{name} row {r}"
                )

                # Check visible vs hidden hyperlink mismatch (R04)
                if hl_target and visible_url and visible_url.startswith(("http://", "https://")) and visible_url != hl_target:
                    cand_id = make_unique_id(kind.replace("_", "-"), title)
                    stats["held"] += 1
                    ledger.append(
                        {
                            "sheet": name,
                            "excel_row": r,
                            "stable_id": cand_id,
                            "disposition": "held",
                            "canonical_id": None,
                            "reason": f"visible_hyperlink_mismatch: visible={visible_url!r} target={hl_target!r}",
                            "next_review_action": "Verify intended destination before publishing.",
                            "review_date": None,
                            "source_fingerprint": fp,
                        }
                    )
                    continue

                if not hl_target:
                    cand_id = make_unique_id(kind.replace("_", "-"), title)
                    stats["held"] += 1
                    ledger.append(
                        {
                            "sheet": name,
                            "excel_row": r,
                            "stable_id": cand_id,
                            "disposition": "held",
                            "canonical_id": None,
                            "reason": "missing_hyperlink",
                            "next_review_action": "Locate official URL before publishing.",
                            "review_date": None,
                            "source_fingerprint": fp,
                        }
                    )
                    continue

                norm_url, err = validate_and_normalize_url(hl_target)
                if err or not norm_url:
                    cand_id = make_unique_id(kind.replace("_", "-"), title)
                    stats["excluded"] += 1
                    ledger.append(
                        {
                            "sheet": name,
                            "excel_row": r,
                            "stable_id": cand_id,
                            "disposition": "excluded",
                            "canonical_id": None,
                            "reason": f"invalid_url:{err}",
                            "review_date": None,
                            "source_fingerprint": fp,
                        }
                    )
                    continue

                if name == "Companies Hiring":
                    if norm_url in canonical_companies:
                        existing = canonical_companies[norm_url]
                        existing["aliases"].append(title)
                        existing["source_count"] += 1
                        stats["merged"] += 1
                        ledger.append(
                            {
                                "sheet": name,
                                "excel_row": r,
                                "stable_id": existing["id"],
                                "disposition": "merged",
                                "canonical_id": existing["id"],
                                "reason": f"duplicate_careers_url_merged_into:{existing['id']}",
                                "review_date": None,
                                "source_fingerprint": fp,
                            }
                        )
                    else:
                        cid = make_unique_id("company", title)
                        canonical_companies[norm_url] = {
                            "id": cid,
                            "kind": "company_lead",
                            "name": title,
                            "aliases": [],
                            "category": row_dict.get("Category", ""),
                            "region": row_dict.get("Region / main hubs", ""),
                            "python_focus_note": row_dict.get("Python focus", ""),
                            "early_career_note": row_dict.get("Early-career friendly", ""),
                            "url": norm_url,
                            "hiring_status": "unverified_lead",
                            "review_status": "unchecked",
                            "checked_on": None,
                            "source_count": 1,
                        }
                        stats["accepted"] += 1
                        ledger.append(
                            {
                                "sheet": name,
                                "excel_row": r,
                                "stable_id": cid,
                                "disposition": "accepted",
                                "canonical_id": cid,
                                "reason": "accepted_company_research_lead",
                                "review_date": None,
                                "source_fingerprint": fp,
                            }
                        )
                    continue

                # Resource sheets
                provider = (
                    row_dict.get("Provider")
                    or row_dict.get("Creator")
                    or row_dict.get("Owner")
                    or row_dict.get("Author / Owner")
                    or ("Let's Code" if name == "Lets Code Resources" else row_dict.get("Platform") or row_dict.get("Category") or "Independent")
                )
                reason_text = (
                    row_dict.get("Why it matters")
                    or row_dict.get("What is inside it")
                    or row_dict.get("What it does")
                    or row_dict.get("What it is")
                    or row_dict.get("Why it is worth your time")
                    or f"Listed under {name} ({row_dict.get('Track') or row_dict.get('Topic') or row_dict.get('Category') or 'general'})."
                )
                context_entry = {
                    "sheet": name,
                    "kind": kind,
                    "title_in_sheet": title,
                    "category": row_dict.get("Track") or row_dict.get("Topic") or row_dict.get("Category") or row_dict.get("Type") or "",
                    "use_case": row_dict.get("Best for") or row_dict.get("Best used for") or row_dict.get("When you would use it") or row_dict.get("Use it when") or "",
                }

                if norm_url in canonical_resources:
                    existing = canonical_resources[norm_url]
                    existing["contexts"].append(context_entry)
                    if kind not in existing["kinds"]:
                        existing["kinds"].append(kind)
                    for t in infer_topics(f"{title} {reason_text} {context_entry['category']}"):
                        if t not in existing["topics"]:
                            existing["topics"].append(t)
                    existing["milestones"] = infer_milestones(existing["topics"])
                    stats["merged"] += 1
                    ledger.append(
                        {
                            "sheet": name,
                            "excel_row": r,
                            "stable_id": existing["id"],
                            "disposition": "merged",
                            "canonical_id": existing["id"],
                            "reason": f"duplicate_canonical_url_merged_into:{existing['id']}",
                            "review_date": None,
                            "source_fingerprint": fp,
                        }
                    )
                else:
                    rid = make_unique_id(kind.replace("_", "-"), title)
                    topics = infer_topics(f"{title} {provider} {reason_text} {context_entry['category']}")
                    # Keep cost unknown unless explicitly stated as free/free_audit/free_tier;
                    # note review_status stays "unchecked" until verified live.
                    raw_cost = row_dict.get("Cost") or row_dict.get("Free?") or row_dict.get("Free tier")
                    cost_val = normalize_cost(raw_cost)
                    # Provider-owned Let's Code tools have pricing uncertainty until verified
                    if name == "Lets Code Resources":
                        cost_val = "unknown"
                    cert_val = normalize_certificate(row_dict.get("Certificate"))
                    level_val = normalize_level(row_dict.get("Level"))

                    canonical_resources[norm_url] = {
                        "id": rid,
                        "kind": kind,
                        "kinds": [kind],
                        "title": title,
                        "provider": provider,
                        "url": norm_url,
                        "topics": topics,
                        "level": level_val,
                        "cost": cost_val,
                        "certificate": cert_val,
                        "format": row_dict.get("Format") or row_dict.get("Type") or row_dict.get("Platform") or "",
                        "reason": reason_text,
                        "milestones": infer_milestones(topics),
                        "contexts": [context_entry],
                        "provider_owned": name == "Lets Code Resources",
                        "core_sequence": name != "Lets Code Resources",
                        "review_status": "unchecked",
                        "checked_on": None,
                    }
                    stats["accepted"] += 1
                    ledger.append(
                        {
                            "sheet": name,
                            "excel_row": r,
                            "stable_id": rid,
                            "disposition": "accepted",
                            "canonical_id": rid,
                            "reason": "accepted_canonical_resource",
                            "review_date": None,
                            "source_fingerprint": fp,
                        }
                    )

            elif name == "Skills Matrix":
                sid = make_unique_id("skill", f"{row_dict.get('Category', '')}-{row_dict.get('Skill', '')}")
                raw_skills.append({"excel_row": r, "id": sid, **row_dict})
                stats["accepted"] += 1
                ledger.append(
                    {
                        "sheet": name,
                        "excel_row": r,
                        "stable_id": sid,
                        "disposition": "accepted",
                        "canonical_id": sid,
                        "reason": "accepted_skill_matrix_row",
                        "review_date": None,
                        "source_fingerprint": fp,
                    }
                )
            elif name == "Roadmap":
                mid = f"M{len(raw_roadmap) + 1:02d}"
                raw_roadmap.append({"excel_row": r, "id": mid, **row_dict})
                stats["accepted"] += 1
                ledger.append(
                    {
                        "sheet": name,
                        "excel_row": r,
                        "stable_id": mid,
                        "disposition": "accepted",
                        "canonical_id": mid,
                        "reason": "accepted_roadmap_milestone",
                        "review_date": None,
                        "source_fingerprint": fp,
                    }
                )
            elif name == "Projects":
                pid = make_unique_id("project", row_dict.get("Project", f"row-{r}"))
                raw_projects.append({"excel_row": r, "id": pid, **row_dict})
                stats["accepted"] += 1
                ledger.append(
                    {
                        "sheet": name,
                        "excel_row": r,
                        "stable_id": pid,
                        "disposition": "accepted",
                        "canonical_id": pid,
                        "reason": "accepted_project_brief",
                        "review_date": None,
                        "source_fingerprint": fp,
                    }
                )
            elif name == "Interview Prep":
                iid = make_unique_id("interview", f"{row_dict.get('Category', '')}-{r}")
                raw_interviews.append({"excel_row": r, "id": iid, **row_dict})
                stats["accepted"] += 1
                ledger.append(
                    {
                        "sheet": name,
                        "excel_row": r,
                        "stable_id": iid,
                        "disposition": "accepted",
                        "canonical_id": iid,
                        "reason": "accepted_interview_prompt",
                        "review_date": None,
                        "source_fingerprint": fp,
                    }
                )

        stats["published_records"] = stats["accepted"]
        sheet_stats[name] = stats

    # Deterministic sorting
    resources_list = sorted(canonical_resources.values(), key=lambda x: (x["kind"], x["id"]))
    companies_list = sorted(canonical_companies.values(), key=lambda x: x["id"])

    total_source_rows = sum(s["source_rows"] for s in sheet_stats.values())
    total_accepted = sum(s["accepted"] for s in sheet_stats.values())
    total_merged = sum(s["merged"] for s in sheet_stats.values())
    total_held = sum(s["held"] for s in sheet_stats.values())
    total_excluded = sum(s["excluded"] for s in sheet_stats.values())

    assert total_source_rows == total_accepted + total_merged + total_held + total_excluded == len(ledger), (
        "Reconciliation invariant failed!"
    )

    coverage = {
        "schema_version": SCHEMA_VERSION,
        "source_edition": SOURCE_EDITION,
        "sheets_audited": len(sheet_names),
        "content_sheets": len(sheet_stats),
        "totals": {
            "source_rows": total_source_rows,
            "hyperlink_cells": total_hl_cells,
            "exact_targets": len(exact_targets_all),
            "accepted_rows": total_accepted,
            "merged_rows": total_merged,
            "held_rows": total_held,
            "excluded_rows": total_excluded,
            "canonical_resources": len(resources_list),
            "canonical_companies": len(companies_list),
            "published_records": total_accepted,
        },
        "by_sheet": list(sheet_stats.values()),
    }

    # Write private outputs
    private_dir = output_root / "private"
    private_dir.mkdir(parents=True, exist_ok=True)
    (private_dir / "source_ledger.json").write_text(
        json.dumps({"schema_version": SCHEMA_VERSION, "source_edition": SOURCE_EDITION, "entries": ledger}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    report_lines = [
        "# Private Workbook Import Report",
        "",
        f"- Source edition: `{SOURCE_EDITION}`",
        f"- Sheets audited: `{len(sheet_names)}` (`{len(sheet_stats)}` content sheets + `Read Me`)",
        f"- Total source rows: `{total_source_rows}`",
        f"- Hyperlink cells: `{total_hl_cells}` (`{len(exact_targets_all)}` distinct exact targets)",
        f"- Dispositions: accepted=`{total_accepted}`, merged=`{total_merged}`, held=`{total_held}`, excluded=`{total_excluded}`",
        "",
        "| Sheet | Source rows | Accepted | Merged | Held | Excluded | Hyperlinks | Published |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for s in sheet_stats.values():
        report_lines.append(
            f"| {s['sheet']} | {s['source_rows']} | {s['accepted']} | {s['merged']} | {s['held']} | {s['excluded']} | {s['hyperlink_cells']} | {s['published_records']} |"
        )
    (private_dir / "import_report.md").write_text("\n".join(report_lines) + "\n", encoding="utf-8")

    # Write public JSON outputs
    data_dir = output_root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)
    (data_dir / "coverage.json").write_text(
        json.dumps(coverage, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (data_dir / "resources.json").write_text(
        json.dumps({"schema_version": SCHEMA_VERSION, "items": resources_list}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (data_dir / "companies.json").write_text(
        json.dumps({"schema_version": SCHEMA_VERSION, "items": companies_list}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )

    if include_authored:
        # Save raw extracted structures to private/raw_extracts.json so authored enrichment
        # scripts can map exact Excel rows without re-opening the workbook or publishing raw prose.
        (private_dir / "raw_extracts.json").write_text(
            json.dumps(
                {
                    "skills": raw_skills,
                    "roadmap": raw_roadmap,
                    "projects": raw_projects,
                    "interviews": raw_interviews,
                },
                indent=2,
                ensure_ascii=False,
            )
            + "\n",
            encoding="utf-8",
        )

    return coverage


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit and import the source Excel workbook.")
    parser.add_argument("--workbook", type=Path, default=DEFAULT_WORKBOOK, help="Path to source .xlsx workbook.")
    parser.add_argument("--output-root", type=Path, default=REPO_ROOT, help="Repository root for private/ and data/.")
    args = parser.parse_args(argv)

    if not args.workbook.is_file():
        print(f"ERROR: Workbook not found: {args.workbook}", file=sys.stderr)
        return 2

    coverage = audit_and_import(args.workbook, args.output_root)
    t = coverage["totals"]
    print(
        f"IMPORT OK: sheets={coverage['sheets_audited']} source_rows={t['source_rows']} "
        f"accepted={t['accepted_rows']} merged={t['merged_rows']} held={t['held_rows']} "
        f"excluded={t['excluded_rows']} canonical_resources={t['canonical_resources']} "
        f"canonical_companies={t['canonical_companies']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
