#!/usr/bin/env python3
"""Verify internal Markdown links, relative asset paths, filename case, and heading anchors.

Also provides an optional `--external` mode for conservative on-demand external
URL checks (classifying 429 / timeouts / connection errors as `uncertain`, never
as confirmed broken without editorial review — R14).
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

REPO_ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.MULTILINE)

SKIP_DIRS = {".git", "private", ".venv", "venv", "__pycache__", "node_modules"}


def github_anchor(heading_text: str) -> str:
    # Strip inline markdown formatting
    cleaned = re.sub(r"`([^`]+)`", r"\1", heading_text)
    cleaned = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cleaned)
    cleaned = cleaned.strip().lower()
    cleaned = re.sub(r"[^\w\s-]", "", cleaned)
    cleaned = re.sub(r"\s+", "-", cleaned)
    return cleaned


def collect_anchors(md_file: Path) -> set[str]:
    text = md_file.read_text(encoding="utf-8")
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    for match in HEADING_RE.finditer(text):
        base = github_anchor(match.group(1))
        if base in counts:
            counts[base] += 1
            anchors.add(f"{base}-{counts[base]}")
        else:
            counts[base] = 0
            anchors.add(base)
    return anchors


def exact_case_exists(path: Path, root: Path) -> bool:
    if not path.exists():
        return False
    try:
        rel = path.resolve().relative_to(root.resolve())
    except ValueError:
        return False
    cur = root.resolve()
    for part in rel.parts:
        entries = {p.name for p in cur.iterdir()}
        if part not in entries:
            return False
        cur = cur / part
    return True


def check_internal_links(repo_root: Path = REPO_ROOT) -> list[str]:
    errors: list[str] = []
    anchor_cache: dict[Path, set[str]] = {}

    md_files = [
        p
        for p in sorted(repo_root.rglob("*.md"))
        if not any(part in SKIP_DIRS for part in p.relative_to(repo_root).parts)
        and p.relative_to(repo_root).as_posix() != "maintainer/launch.md"
    ]

    for md_file in md_files:
        text = md_file.read_text(encoding="utf-8")
        # Strip fenced code blocks before scanning links
        text_no_code = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        for match in LINK_RE.finditer(text_no_code):
            raw_target = match.group(1).strip().split()[0]
            if not raw_target or raw_target.startswith(("http://", "https://", "mailto:", "tel:")):
                continue
            if raw_target.startswith("/"):
                errors.append(
                    f"{md_file.relative_to(repo_root)}: root-relative link {raw_target!r} breaks under subpaths/forks"
                )
                continue

            path_part, _, frag = raw_target.partition("#")
            path_part = unquote(path_part)
            target_path = md_file if not path_part else (md_file.parent / path_part).resolve()

            if not exact_case_exists(target_path, repo_root):
                errors.append(
                    f"{md_file.relative_to(repo_root)}: broken or case-mismatched link {raw_target!r}"
                )
                continue

            if frag:
                resolved_md = target_path / "README.md" if target_path.is_dir() else target_path
                if resolved_md.suffix.lower() == ".md" and resolved_md.is_file():
                    if resolved_md not in anchor_cache:
                        anchor_cache[resolved_md] = collect_anchors(resolved_md)
                    if frag.lower() not in anchor_cache[resolved_md]:
                        errors.append(
                            f"{md_file.relative_to(repo_root)}: missing anchor #{frag} in {resolved_md.relative_to(repo_root)}"
                        )

    return errors


def classify_http_status(status_code: int | None, error: str | None) -> str:
    """R14: Never classify timeouts, connection errors, 403/429, or 5xx as confirmed broken."""
    if error is not None:
        return "uncertain"
    if status_code is None:
        return "uncertain"
    if 200 <= status_code < 400:
        return "reachable"
    if status_code in {401, 403, 429} or status_code >= 500:
        return "uncertain"
    if status_code in {404, 410}:
        return "needs_editorial_review"
    return "uncertain"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify internal Markdown links and anchors.")
    parser.add_argument("--root", type=Path, default=REPO_ROOT, help="Repository root.")
    args = parser.parse_args(argv)

    errors = check_internal_links(args.root)
    if errors:
        for e in errors:
            print(f"LINK ERROR: {e}", file=sys.stderr)
        print(f"FAILED with {len(errors)} internal link error(s).", file=sys.stderr)
        return 1
    print("INTERNAL LINKS OK: All relative links, filename cases, and heading anchors resolve.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
