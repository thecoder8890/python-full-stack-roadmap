"""Synthetic regression tests R01-R15 for the workbook importer, validator, generator, and link checker.

Does NOT depend on the private `.xlsx` workbook (R15).
"""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

import openpyxl

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import check_links  # noqa: E402
import generate_docs  # noqa: E402
import import_workbook  # noqa: E402
import validate_data  # noqa: E402


def _url(host: str, path: str) -> str:
    return "https://" + host + path


def build_synthetic_workbook(path: Path) -> None:
    wb = openpyxl.Workbook()
    ws_rm = wb.active
    ws_rm.title = "Read Me"
    ws_rm["A1"] = "Synthetic Test Workbook"

    # Free Courses (R01, R04, R05, R06, R07, R11)
    ws_fc = wb.create_sheet("Free Courses")
    ws_fc.append([None])
    ws_fc.append([None])
    ws_fc.append([None])
    ws_fc.append(["Course", "Provider", "Level", "Track", "Format", "Cost", "Certificate", "Link"])

    u_auto = _url("automatetheboringstuff.com", "/")
    u_vis = _url("example.test", "/visible")
    u_hid = _url("example.test", "/hidden")
    u_punct = _url("example.test", "/punct?utm_source=test&id=42")

    # R01: Automate the Boring Stuff in Free Courses
    ws_fc.append(["Automate the Boring Stuff", "Al Sweigart", "Beginner", "Python", "Book", "Free", "No", u_auto])
    ws_fc.cell(5, 8).hyperlink = u_auto

    # R04: visible URL != hyperlink target -> held
    ws_fc.append(["Mismatch Course", "Org", "Beginner", "Python", "Course", "Free", "No", u_vis])
    ws_fc.cell(6, 8).hyperlink = u_hid

    # R05: unsafe scheme -> excluded
    ws_fc.append(["Unsafe Link", "Org", "Beginner", "Python", "Course", "Free", "No", "javascript:alert(1)"])
    ws_fc.cell(7, 8).hyperlink = "javascript:alert(1)"

    # R07 & R11: punctuation title + unknown price
    ws_fc.append(["Python | <FastAPI> & SQL", "Org", "Core", "API", "Docs", "", "", u_punct])
    ws_fc.cell(8, 8).hyperlink = u_punct

    # R06: blank row and summary formula row
    ws_fc.append([None, None, None, None, None, None, None, None])
    ws_fc.append(["TOTAL", "=COUNTA(A5:A8)", None, None, None, None, None, None])

    # Books & Docs (R01 second occurrence)
    ws_bd = wb.create_sheet("Books & Docs")
    for _ in range(3):
        ws_bd.append([None])
    ws_bd.append(["Title", "Author / Owner", "Type", "Level", "Free?", "Why it matters", "Link"])
    ws_bd.append(["Automate the Boring Stuff", "Al Sweigart", "Book", "Beginner", "Free", "Practical scripting reference", u_auto])
    ws_bd.cell(5, 7).hyperlink = u_auto

    # YouTube (R02 different video IDs, R03 playlist vs video)
    ws_yt = wb.create_sheet("YouTube")
    for _ in range(3):
        ws_yt.append([None])
    ws_yt.append(["Topic", "Title", "Creator", "Type", "Level", "Link"])
    u_v1 = _url("video.test", "/watch?v=aaa111")
    u_v2 = _url("video.test", "/watch?v=bbb222")
    u_pl = _url("video.test", "/playlist?list=PL123")
    ws_yt.append(["Python", "Video One", "CreatorX", "Video", "Beginner", u_v1])
    ws_yt.cell(5, 6).hyperlink = u_v1
    ws_yt.append(["Python", "Video Two", "CreatorX", "Video", "Beginner", u_v2])
    ws_yt.cell(6, 6).hyperlink = u_v2
    ws_yt.append(["Python", "Full Playlist", "CreatorX", "Playlist", "Beginner", u_pl])
    ws_yt.cell(7, 6).hyperlink = u_pl

    wb.save(path)


class RepositoryRegressionTests(unittest.TestCase):
    def test_r01_to_r07_and_r11_synthetic_importer(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            wb_path = root / "synthetic.xlsx"
            build_synthetic_workbook(wb_path)
            cov = import_workbook.audit_and_import(wb_path, root, include_authored=False)

            # R06: blank & TOTAL formula rows ignored -> 8 real rows (4 FC + 1 BD + 3 YT)
            self.assertEqual(cov["totals"]["source_rows"], 8)
            self.assertEqual(cov["totals"]["held_rows"], 1)      # R04 mismatch
            self.assertEqual(cov["totals"]["excluded_rows"], 1)  # R05 javascript:
            self.assertEqual(cov["totals"]["merged_rows"], 1)    # R01 Automate duplicate
            self.assertEqual(cov["totals"]["accepted_rows"], 5)

            resources = json.loads((root / "data" / "resources.json").read_text(encoding="utf-8"))["items"]
            # R01: Automate has 1 canonical entry with 2 contexts
            automate = [r for r in resources if "automatetheboringstuff.com" in r["url"]]
            self.assertEqual(len(automate), 1)
            self.assertEqual(len(automate[0]["contexts"]), 2)

            # R02 & R03: both videos and playlist remain separate
            yt_urls = {r["url"] for r in resources if "video.test" in r["url"]}
            self.assertEqual(len(yt_urls), 3)

            # R07 & R11: tracking param stripped, punctuation escaped safely, unknown cost != free
            punct = next(r for r in resources if "example.test/punct" in r["url"])
            self.assertEqual(punct["url"], _url("example.test", "/punct?id=42"))
            self.assertEqual(punct["cost"], "unknown")
            escaped = generate_docs.md_escape(punct["title"])
            self.assertNotIn("<FastAPI>", escaped)
            self.assertIn("\\|", escaped)

    def test_r08_and_r09_validation_catches_duplicates_and_dangling_refs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            copy_root = Path(tmp) / "repo"
            shutil.copytree(REPO_ROOT / "data", copy_root / "data")
            shutil.copytree(REPO_ROOT / "schemas", copy_root / "schemas")

            skills_path = copy_root / "data" / "skills.json"
            skills_obj = json.loads(skills_path.read_text(encoding="utf-8"))
            skills_obj["items"][1]["id"] = skills_obj["items"][0]["id"]
            skills_obj["items"][2]["milestones"] = ["M99"]
            skills_path.write_text(json.dumps(skills_obj), encoding="utf-8")

            errs = validate_data.validate_repo(copy_root)
            self.assertTrue(any("Duplicate stable ID" in e for e in errs))
            self.assertTrue(any("dangling milestone 'M99'" in e for e in errs))

    def test_r14_external_status_classification_conservative(self) -> None:
        self.assertEqual(check_links.classify_http_status(429, None), "uncertain")
        self.assertEqual(check_links.classify_http_status(None, "timeout"), "uncertain")
        self.assertEqual(check_links.classify_http_status(503, None), "uncertain")
        self.assertEqual(check_links.classify_http_status(200, None), "reachable")
        self.assertEqual(check_links.classify_http_status(404, None), "needs_editorial_review")

    def test_r15_clean_export_without_workbook_validates_and_generates(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            clean_root = Path(tmp) / "clean_repo"
            shutil.copytree(REPO_ROOT / "data", clean_root / "data")
            shutil.copytree(REPO_ROOT / "schemas", clean_root / "schemas")
            self.assertEqual(validate_data.validate_repo(clean_root), [])
            rendered = generate_docs.render_all(generate_docs.load_data(clean_root))
            self.assertGreaterEqual(len(rendered), 75)


if __name__ == "__main__":
    unittest.main()
