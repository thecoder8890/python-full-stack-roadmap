"""Unit tests for the first-booking duplicate checker and exercise solution."""

from __future__ import annotations

import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
CHECK_SCRIPT = BASE_DIR / "check.py"
SOLUTION_SCRIPT = BASE_DIR / "exercise" / "solution.py"

sys.path.insert(0, str(BASE_DIR))
import check  # noqa: E402


class FirstBookingCheckerTests(unittest.TestCase):
    def _run_cli(self, script: Path, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(script), *args],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_clean_fixture_exits_zero(self) -> None:
        proc = self._run_cli(CHECK_SCRIPT, str(BASE_DIR / "clean.csv"))
        self.assertEqual(proc.returncode, 0)
        self.assertEqual(proc.stdout.strip(), "SUMMARY rows=3 unique=3 duplicates=0")
        self.assertEqual(proc.stderr, "")

    def test_sample_fixture_reports_duplicate_and_exits_one(self) -> None:
        proc = self._run_cli(CHECK_SCRIPT, str(BASE_DIR / "sample.csv"))
        self.assertEqual(proc.returncode, 1)
        self.assertEqual(
            proc.stdout.strip().splitlines(),
            [
                "DUPLICATE row=4 first=2 room=A slot=09",
                "SUMMARY rows=4 unique=3 duplicates=1",
            ],
        )
        self.assertEqual(proc.stderr, "")

    def test_invalid_fixture_exits_two_without_summary(self) -> None:
        proc = self._run_cli(CHECK_SCRIPT, str(BASE_DIR / "invalid.csv"))
        self.assertEqual(proc.returncode, 2)
        self.assertEqual(proc.stdout, "")
        self.assertIn("line 3", proc.stderr)

    def test_missing_file_prints_short_error_without_traceback(self) -> None:
        proc = self._run_cli(CHECK_SCRIPT, str(BASE_DIR / "does-not-exist.csv"))
        self.assertEqual(proc.returncode, 2)
        self.assertIn("File not found", proc.stderr)
        self.assertNotIn("Traceback", proc.stderr)

    def test_header_only_file_is_valid_zero_counts(self) -> None:
        result = check.check_stream(io.StringIO("room,slot\n"))
        self.assertEqual(result.rows, 0)
        self.assertEqual(result.unique, 0)
        self.assertEqual(result.duplicates, ())

    def test_empty_file_is_rejected(self) -> None:
        with self.assertRaises(check.ValidationError) as ctx:
            check.check_stream(io.StringIO(""))
        self.assertEqual(ctx.exception.line_number, 1)

    def test_bom_crlf_whitespace_case_and_leading_zeros(self) -> None:
        payload = "\ufeffroom,slot\r\n A , 09 \r\na,09\r\nA,9\r\nA,09\r\n"
        result = check.check_stream(io.StringIO(payload))
        self.assertEqual(result.rows, 4)
        self.assertEqual(result.unique, 3)
        self.assertEqual(len(result.duplicates), 1)
        self.assertEqual(result.duplicates[0].row, 5)
        self.assertEqual(result.duplicates[0].first, 2)
        self.assertEqual(result.duplicates[0].slot, "09")

    def test_blank_line_is_rejected(self) -> None:
        payload = "room,slot\nA,09\n\nB,09\n"
        with self.assertRaises(check.ValidationError) as ctx:
            check.check_stream(io.StringIO(payload))
        self.assertEqual(ctx.exception.line_number, 3)

    def test_group_by_room_exercise_solution(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            csv_file = Path(tmp) / "multi.csv"
            csv_file.write_text("room,slot\nB,09\nA,09\nA,09\nB,09\nA,09\n", encoding="utf-8")
            proc = self._run_cli(SOLUTION_SCRIPT, "--group-by-room", str(csv_file))
            self.assertEqual(proc.returncode, 1)
            self.assertEqual(
                proc.stdout.strip().splitlines(),
                [
                    "ROOM_DUPLICATES A=2",
                    "ROOM_DUPLICATES B=1",
                    "SUMMARY rows=5 unique=2 duplicates=3",
                ],
            )


if __name__ == "__main__":
    unittest.main()
