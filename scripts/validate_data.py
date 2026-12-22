#!/usr/bin/env python3
"""Validate all public JSON datasets in data/ against schemas/catalog.schema.json.

Runs without the source Excel workbook or any third-party packages.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from urllib.parse import urlparse

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
SCHEMA_PATH = REPO_ROOT / "schemas" / "catalog.schema.json"


def validate_repo(repo_root: Path = REPO_ROOT) -> list[str]:
    errors: list[str] = []
    data_dir = repo_root / "data"
    schema = json.loads((repo_root / "schemas" / "catalog.schema.json").read_text(encoding="utf-8"))
    vocab = schema["controlled_vocabularies"]
    req = schema["required_fields"]

    def load_json(name: str) -> dict:
        p = data_dir / name
        if not p.is_file():
            errors.append(f"Missing required data file: {p.relative_to(repo_root)}")
            return {}
        return json.loads(p.read_text(encoding="utf-8"))

    coverage = load_json("coverage.json")
    roadmap = load_json("roadmap.json")
    skills = load_json("skills.json")
    projects = load_json("projects.json")
    interviews = load_json("interviews.json")
    resources = load_json("resources.json")
    companies = load_json("companies.json")

    if errors:
        return errors

    # 1. Schema version checks
    for name, obj in [
        ("coverage.json", coverage),
        ("roadmap.json", roadmap),
        ("skills.json", skills),
        ("projects.json", projects),
        ("interviews.json", interviews),
        ("resources.json", resources),
        ("companies.json", companies),
    ]:
        if obj.get("schema_version") != schema["schema_version"]:
            errors.append(f"{name}: schema_version {obj.get('schema_version')!r} != {schema['schema_version']!r}")

    # 2. Coverage reconciliation
    t = coverage.get("totals", {})
    reconciled = t.get("accepted_rows", 0) + t.get("merged_rows", 0) + t.get("held_rows", 0) + t.get("excluded_rows", 0)
    if t.get("source_rows") != reconciled:
        errors.append(f"coverage.json: source_rows ({t.get('source_rows')}) != sum of dispositions ({reconciled})")

    # 3. Roadmap checks: 14 milestones, 52 distinct weeks
    ms_ids = {m["id"] for m in roadmap.get("milestones", [])}
    week_ids = [w["id"] for w in roadmap.get("weeks", [])]
    if len(ms_ids) != 14:
        errors.append(f"roadmap.json: expected 14 milestones, got {len(ms_ids)}")
    if len(week_ids) != 52 or len(set(week_ids)) != 52:
        errors.append(f"roadmap.json: expected 52 distinct weeks, got {len(week_ids)} ({len(set(week_ids))} unique)")

    # 4. Global ID uniqueness & cross-reference integrity
    seen_ids: dict[str, str] = {}

    def check_unique_id(item_id: str, source_file: str) -> None:
        if not item_id or not isinstance(item_id, str):
            errors.append(f"{source_file}: missing or invalid id")
            return
        if item_id in seen_ids:
            errors.append(f"Duplicate stable ID {item_id!r} in {source_file} and {seen_ids[item_id]}")
        else:
            seen_ids[item_id] = source_file

    # Skills
    skill_ids = set()
    for item in skills.get("items", []):
        check_unique_id(item.get("id", ""), "skills.json")
        skill_ids.add(item.get("id", ""))
        for field in req["skill"]:
            if field not in item:
                errors.append(f"skills.json:{item.get('id')}: missing field {field!r}")
        if item.get("level") not in vocab["level"]:
            errors.append(f"skills.json:{item.get('id')}: invalid level {item.get('level')!r}")
        for mid in item.get("milestones", []):
            if mid not in ms_ids:
                errors.append(f"skills.json:{item.get('id')}: dangling milestone {mid!r}")

    # Projects
    project_ids = set()
    for item in projects.get("items", []):
        check_unique_id(item.get("id", ""), "projects.json")
        project_ids.add(item.get("id", ""))
        for field in req["project"]:
            if field not in item:
                errors.append(f"projects.json:{item.get('id')}: missing field {field!r}")
        if item.get("status") not in vocab["project_status"]:
            errors.append(f"projects.json:{item.get('id')}: invalid status {item.get('status')!r}")
        for mid in item.get("milestones", []):
            if mid not in ms_ids:
                errors.append(f"projects.json:{item.get('id')}: dangling milestone {mid!r}")
        for sid in item.get("skills", []):
            if sid not in skill_ids:
                errors.append(f"projects.json:{item.get('id')}: dangling skill {sid!r}")

    # Interviews
    for item in interviews.get("items", []):
        check_unique_id(item.get("id", ""), "interviews.json")
        for field in req["interview"]:
            if field not in item:
                errors.append(f"interviews.json:{item.get('id')}: missing field {field!r}")
        if item.get("milestone_id") not in ms_ids:
            errors.append(f"interviews.json:{item.get('id')}: dangling milestone {item.get('milestone_id')!r}")

    # Resources
    for item in resources.get("items", []):
        check_unique_id(item.get("id", ""), "resources.json")
        for field in req["resource"]:
            if field not in item:
                errors.append(f"resources.json:{item.get('id')}: missing field {field!r}")
        if item.get("kind") not in vocab["kind"]:
            errors.append(f"resources.json:{item.get('id')}: invalid kind {item.get('kind')!r}")
        if item.get("cost") not in vocab["cost"]:
            errors.append(f"resources.json:{item.get('id')}: invalid cost {item.get('cost')!r}")
        if item.get("review_status") == "unchecked" and item.get("checked_on") is not None:
            errors.append(f"resources.json:{item.get('id')}: unchecked record must have checked_on=null")
        parsed = urlparse(item.get("url", ""))
        if parsed.scheme not in {"http", "https"} or not parsed.netloc or parsed.username or parsed.password:
            errors.append(f"resources.json:{item.get('id')}: unsafe URL {item.get('url')!r}")
        for mid in item.get("milestones", []):
            if mid not in ms_ids:
                errors.append(f"resources.json:{item.get('id')}: dangling milestone {mid!r}")

    # Companies
    for item in companies.get("items", []):
        check_unique_id(item.get("id", ""), "companies.json")
        parsed = urlparse(item.get("url", ""))
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            errors.append(f"companies.json:{item.get('id')}: unsafe URL {item.get('url')!r}")

    return errors


def main() -> int:
    errors = validate_repo(REPO_ROOT)
    if errors:
        for err in errors:
            print(f"VALIDATION ERROR: {err}", file=sys.stderr)
        print(f"FAILED with {len(errors)} error(s).", file=sys.stderr)
        return 1
    print("VALIDATION OK: All data files, schema rules, IDs, URLs, and cross-references passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
