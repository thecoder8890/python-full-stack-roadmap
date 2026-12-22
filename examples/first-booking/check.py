#!/usr/bin/env python3
"""Standard-library booking duplicate checker (first working exercise).

Reads a UTF-8 (with optional BOM) CSV file with exact header `room,slot`
and reports duplicate `(room, slot)` reservations along with the first
physical line number where each pair appeared.

Exit codes:
  0  Valid input with no duplicate `(room, slot)` pairs.
  1  Valid input containing one or more duplicate `(room, slot)` pairs.
  2  Missing file or malformed CSV input.
"""

from __future__ import annotations

import csv
import io
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO


class ValidationError(ValueError):
    """Raised when the CSV structure or a row violates input rules."""

    def __init__(self, message: str, line_number: int | None = None) -> None:
        super().__init__(message)
        self.line_number = line_number


@dataclass(frozen=True)
class DuplicateMatch:
    row: int
    first: int
    room: str
    slot: str


@dataclass(frozen=True)
class CheckResult:
    rows: int
    unique: int
    duplicates: tuple[DuplicateMatch, ...]


def check_stream(stream: TextIO) -> CheckResult:
    r"""Validate and scan a CSV stream for duplicate (room, slot) pairs.

    Clean input returns zero duplicates:

    >>> import io
    >>> check_stream(io.StringIO("room,slot\nA,09\nB,09\n"))
    CheckResult(rows=2, unique=2, duplicates=())

    Duplicate (room, slot) pairs report the physical line and first occurrence:

    >>> check_stream(io.StringIO("room,slot\nA,09\nA,09\n")).duplicates
    (DuplicateMatch(row=3, first=2, room='A', slot='09'),)

    An empty stream raises ValidationError:

    >>> check_stream(io.StringIO(""))
    Traceback (most recent call last):
        ...
    check.ValidationError: Input file is empty; expected header 'room,slot'.
    """
    raw_lines = stream.read().splitlines(keepends=False)
    if not raw_lines:
        raise ValidationError("Input file is empty; expected header 'room,slot'.", line_number=1)

    # Strip optional UTF-8 BOM if present on the first line.
    if raw_lines[0].startswith("\ufeff"):
        raw_lines[0] = raw_lines[0].lstrip("\ufeff")

    header_row = _parse_single_csv_line(raw_lines[0], line_number=1)
    if header_row != ["room", "slot"]:
        raise ValidationError(
            f"Invalid header {header_row!r}; expected exact columns ['room', 'slot'].",
            line_number=1,
        )

    first_seen: dict[tuple[str, str], int] = {}
    duplicates: list[DuplicateMatch] = []
    data_rows = 0

    for line_number, raw_line in enumerate(raw_lines[1:], start=2):
        if raw_line == "":
            raise ValidationError("Blank line is not allowed.", line_number=line_number)

        fields = _parse_single_csv_line(raw_line, line_number=line_number)
        if len(fields) != 2:
            raise ValidationError(
                f"Expected exactly 2 fields (room, slot), got {len(fields)}.",
                line_number=line_number,
            )

        room = fields[0].strip()
        slot = fields[1].strip()
        if not room or not slot:
            raise ValidationError(
                "Both 'room' and 'slot' must be non-empty.",
                line_number=line_number,
            )

        data_rows += 1
        key = (room, slot)
        if key in first_seen:
            duplicates.append(
                DuplicateMatch(row=line_number, first=first_seen[key], room=room, slot=slot)
            )
        else:
            first_seen[key] = line_number

    return CheckResult(
        rows=data_rows,
        unique=len(first_seen),
        duplicates=tuple(duplicates),
    )


def _parse_single_csv_line(raw_line: str, line_number: int) -> list[str]:
    """Parse one physical line strictly so embedded newlines are rejected."""
    try:
        parsed = list(csv.reader(io.StringIO(raw_line), strict=True))
    except csv.Error as exc:
        raise ValidationError(f"Malformed CSV syntax: {exc}", line_number=line_number) from exc

    if len(parsed) != 1:
        raise ValidationError(
            "Embedded newlines or empty records are not allowed.",
            line_number=line_number,
        )
    return parsed[0]


def check_file(path: Path) -> CheckResult:
    """Open a UTF-8 CSV file (with optional BOM) and run `check_stream`."""
    try:
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            return check_stream(handle)
    except UnicodeDecodeError as exc:
        raise ValidationError(f"File is not valid UTF-8: {exc}") from exc


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) != 1 or args[0] in {"-h", "--help"}:
        usage = "Usage: python3 examples/first-booking/check.py <csv-path>"
        if args and args[0] in {"-h", "--help"}:
            print(usage)
            return 0
        print(f"ERROR: {usage}", file=sys.stderr)
        return 2

    target = Path(args[0])
    if not target.is_file():
        print(f"ERROR: File not found: {target}", file=sys.stderr)
        return 2

    try:
        result = check_file(target)
    except ValidationError as exc:
        loc = f"line {exc.line_number}: " if exc.line_number is not None else ""
        print(f"ERROR: {loc}{exc}", file=sys.stderr)
        return 2

    for dup in result.duplicates:
        print(f"DUPLICATE row={dup.row} first={dup.first} room={dup.room} slot={dup.slot}")

    print(
        f"SUMMARY rows={result.rows} unique={result.unique} duplicates={len(result.duplicates)}"
    )
    return 1 if result.duplicates else 0


if __name__ == "__main__":
    raise SystemExit(main())
