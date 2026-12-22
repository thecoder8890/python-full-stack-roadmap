#!/usr/bin/env python3
"""Reference solution for the --group-by-room exercise."""

from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

# Allow running directly from the repository root without installing a package.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from check import CheckResult, ValidationError, check_file  # noqa: E402


def group_duplicates_by_room(result: CheckResult) -> list[tuple[str, int]]:
    """Return deterministic (room, duplicate_count) pairs sorted by room."""
    counts = Counter(match.room for match in result.duplicates)
    return sorted(counts.items(), key=lambda item: item[0])


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check a booking CSV for duplicates, optionally grouped by room."
    )
    parser.add_argument("csv_path", type=Path, help="Path to the room,slot CSV file.")
    parser.add_argument(
        "--group-by-room",
        action="store_true",
        help="Output duplicate counts grouped by room in deterministic alphabetical order.",
    )
    args = parser.parse_args(argv)

    if not args.csv_path.is_file():
        print(f"ERROR: File not found: {args.csv_path}", file=sys.stderr)
        return 2

    try:
        result = check_file(args.csv_path)
    except ValidationError as exc:
        loc = f"line {exc.line_number}: " if exc.line_number is not None else ""
        print(f"ERROR: {loc}{exc}", file=sys.stderr)
        return 2

    if args.group_by_room:
        for room, count in group_duplicates_by_room(result):
            print(f"ROOM_DUPLICATES {room}={count}")
    else:
        for dup in result.duplicates:
            print(f"DUPLICATE row={dup.row} first={dup.first} room={dup.room} slot={dup.slot}")

    print(
        f"SUMMARY rows={result.rows} unique={result.unique} duplicates={len(result.duplicates)}"
    )
    return 1 if result.duplicates else 0


if __name__ == "__main__":
    raise SystemExit(main())
