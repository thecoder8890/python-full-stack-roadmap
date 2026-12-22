"""Shared black-box contract test suite (C01-C14) + database concurrency proof.

Runs unchanged against any BASE_URL (DRF or FastAPI) when BOOKING_BASE_URL is set,
or directly against an isolated in-process FastAPI + SQLite instance when run
standalone with `python3 -m unittest examples/booking/contract/test_contract.py`.
"""

from __future__ import annotations

import json
import os
import sqlite3
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from typing import Any
from urllib.error import HTTPError
from urllib.request import Request, urlopen

FASTAPI_DIR = Path(__file__).resolve().parent.parent / "fastapi"
sys.path.insert(0, str(FASTAPI_DIR))


class HttpAdapter:
    """Minimal HTTP adapter supporting either a live BASE_URL or FastAPI TestClient."""

    def __init__(self, base_url: str | None = None, test_client: Any = None) -> None:
        self.base_url = base_url.rstrip("/") if base_url else None
        self.client = test_client

    def request(
        self,
        method: str,
        path: str,
        *,
        json_body: Any = None,
        raw_body: bytes | None = None,
        token: str | None = None,
    ) -> tuple[int, Any]:
        headers = {"Content-Type": "application/json"}
        if token:
            headers["Authorization"] = f"Bearer {token}"

        if self.client is not None:
            if raw_body is not None:
                resp = self.client.request(method, path, content=raw_body, headers=headers)
            else:
                resp = self.client.request(method, path, json=json_body, headers=headers)
            body = None
            if resp.content:
                try:
                    body = resp.json()
                except Exception:
                    body = resp.text
            return resp.status_code, body

        data = raw_body if raw_body is not None else (json.dumps(json_body).encode("utf-8") if json_body is not None else None)
        req = Request(f"{self.base_url}{path}", data=data, headers=headers, method=method)
        try:
            with urlopen(req, timeout=10) as resp:
                raw = resp.read()
                return resp.status, (json.loads(raw.decode("utf-8")) if raw else None)
        except HTTPError as err:
            raw = err.read()
            return err.code, (json.loads(raw.decode("utf-8")) if raw else None)


class BookingContractTestCase(unittest.TestCase):
    """Black-box contract verification C01-C14."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.base_url = os.environ.get("BOOKING_BASE_URL")
        cls.tmp_dir = None
        cls.app = None
        if cls.base_url:
            cls.api = HttpAdapter(base_url=cls.base_url)
        else:
            try:
                from fastapi.testclient import TestClient
                from app import create_app
            except ImportError as exc:
                raise unittest.SkipTest(
                    "Set BOOKING_BASE_URL or install fastapi+httpx to run HTTP contract tests."
                ) from exc
            cls.tmp_dir = tempfile.TemporaryDirectory()
            cls.db_path = Path(cls.tmp_dir.name) / "contract_test.sqlite3"
            cls.app = create_app(db_path=str(cls.db_path), app_env="test", clock_iso="2026-12-22T00:00:00Z")
            cls.api = HttpAdapter(test_client=TestClient(cls.app, raise_server_exceptions=False))

    @classmethod
    def tearDownClass(cls) -> None:
        if cls.tmp_dir is not None:
            cls.tmp_dir.cleanup()

    def setUp(self) -> None:
        status_code, _ = self.api.request("POST", "/_test/reset")
        self.assertEqual(status_code, 204)

    def _login(self, username: str) -> str:
        code, body = self.api.request("POST", "/auth/login", json_body={"username": username, "password": "demo-password"})
        self.assertEqual(code, 200)
        return body["token"]

    def test_c01_anonymous_slots_ordered_without_owner_fields(self) -> None:
        code, body = self.api.request("GET", "/slots")
        self.assertEqual(code, 200)
        items = body["items"]
        self.assertGreaterEqual(len(items), 4)
        self.assertEqual(items, sorted(items, key=lambda s: (s["starts_at"], s["id"])))
        for item in items:
            self.assertNotIn("user_id", item)
            self.assertNotIn("owner", item)
            self.assertTrue(item["available"])

    def test_c02_anonymous_reservation_rejected(self) -> None:
        code, body = self.api.request("POST", "/bookings", json_body={"slot_id": 101})
        self.assertEqual(code, 401)
        self.assertEqual(body["error"]["code"], "unauthorized")
        _, slots = self.api.request("GET", "/slots")
        slot_101 = next(s for s in slots["items"] if s["id"] == 101)
        self.assertTrue(slot_101["available"])

    def test_c03_successful_booking_updates_owner_list_and_availability(self) -> None:
        alice = self._login("alice")
        code, booking = self.api.request("POST", "/bookings", json_body={"slot_id": 101}, token=alice)
        self.assertEqual(code, 201)
        self.assertEqual(booking["slot_id"], 101)
        self.assertEqual(booking["status"], "active")

        code, my_list = self.api.request("GET", "/bookings", token=alice)
        self.assertEqual(code, 200)
        self.assertEqual(len(my_list["items"]), 1)
        self.assertEqual(my_list["items"][0]["id"], booking["id"])

        _, slots = self.api.request("GET", "/slots")
        self.assertFalse(next(s for s in slots["items"] if s["id"] == 101)["available"])

    def test_c04_unknown_malformed_and_past_slots_distinct(self) -> None:
        alice = self._login("alice")
        # Malformed JSON -> 400
        code, body = self.api.request("POST", "/bookings", raw_body=b"{not-json", token=alice)
        self.assertEqual(code, 400)
        self.assertEqual(body["error"]["code"], "invalid_json")
        # Invalid type -> 422
        code, body = self.api.request("POST", "/bookings", json_body={"slot_id": "101"}, token=alice)
        self.assertEqual(code, 422)
        self.assertEqual(body["error"]["code"], "invalid_input")
        # Unknown slot -> 404
        code, body = self.api.request("POST", "/bookings", json_body={"slot_id": 99999}, token=alice)
        self.assertEqual(code, 404)
        self.assertEqual(body["error"]["code"], "not_found")
        # Past slot -> 409 slot_closed
        code, body = self.api.request("POST", "/bookings", json_body={"slot_id": 100}, token=alice)
        self.assertEqual(code, 409)
        self.assertEqual(body["error"]["code"], "slot_closed")

    def test_c05_extra_owner_field_rejected(self) -> None:
        alice = self._login("alice")
        code, body = self.api.request("POST", "/bookings", json_body={"slot_id": 101, "owner": "bob"}, token=alice)
        self.assertEqual(code, 422)
        self.assertEqual(body["error"]["code"], "invalid_input")
        _, slots = self.api.request("GET", "/slots")
        self.assertTrue(next(s for s in slots["items"] if s["id"] == 101)["available"])

    def test_c06_concurrent_race_on_same_slot(self) -> None:
        alice = self._login("alice")
        bob = self._login("bob")
        barrier = threading.Barrier(2, timeout=5)
        outcomes: list[tuple[int, Any]] = []
        lock = threading.Lock()

        def worker(tok: str) -> None:
            barrier.wait()
            res = self.api.request("POST", "/bookings", json_body={"slot_id": 101}, token=tok)
            with lock:
                outcomes.append(res)

        t1 = threading.Thread(target=worker, args=(alice,))
        t2 = threading.Thread(target=worker, args=(bob,))
        t1.start()
        t2.start()
        t1.join(timeout=10)
        t2.join(timeout=10)

        codes = sorted(code for code, _ in outcomes)
        self.assertEqual(codes, [201, 409])
        conflict_body = next(body for code, body in outcomes if code == 409)
        self.assertEqual(conflict_body["error"]["code"], "slot_taken")

        # Independent verification: exactly one active booking across both users
        _, a_list = self.api.request("GET", "/bookings", token=alice)
        _, b_list = self.api.request("GET", "/bookings", token=bob)
        self.assertEqual(len(a_list["items"]) + len(b_list["items"]), 1)

    def test_c07_different_rooms_same_time_both_succeed(self) -> None:
        alice = self._login("alice")
        bob = self._login("bob")
        c1, _ = self.api.request("POST", "/bookings", json_body={"slot_id": 101}, token=alice)
        c2, _ = self.api.request("POST", "/bookings", json_body={"slot_id": 102}, token=bob)
        self.assertEqual((c1, c2), (201, 201))

    def test_c08_cross_user_isolation_and_delete_denial(self) -> None:
        alice = self._login("alice")
        bob = self._login("bob")
        _, created = self.api.request("POST", "/bookings", json_body={"slot_id": 101}, token=alice)
        code, bob_list = self.api.request("GET", "/bookings", token=bob)
        self.assertEqual(code, 200)
        self.assertEqual(bob_list["items"], [])
        code, body = self.api.request("DELETE", f"/bookings/{created['id']}", token=bob)
        self.assertEqual(code, 404)
        self.assertEqual(body["error"]["code"], "not_found")

    def test_c09_c10_c11_idempotent_cancel_rebook_and_stale_delete_safety(self) -> None:
        alice = self._login("alice")
        bob = self._login("bob")
        _, b1 = self.api.request("POST", "/bookings", json_body={"slot_id": 101}, token=alice)
        # C09: cancel twice
        self.assertEqual(self.api.request("DELETE", f"/bookings/{b1['id']}", token=alice)[0], 204)
        self.assertEqual(self.api.request("DELETE", f"/bookings/{b1['id']}", token=alice)[0], 204)
        # C10: Bob rebooks with a new ID
        c2, b2 = self.api.request("POST", "/bookings", json_body={"slot_id": 101}, token=bob)
        self.assertEqual(c2, 201)
        self.assertNotEqual(b2["id"], b1["id"])
        # C11: Alice retrying old DELETE cannot cancel Bob's new booking
        self.assertEqual(self.api.request("DELETE", f"/bookings/{b1['id']}", token=alice)[0], 204)
        _, bob_list = self.api.request("GET", "/bookings", token=bob)
        self.assertEqual(len(bob_list["items"]), 1)
        self.assertEqual(bob_list["items"][0]["id"], b2["id"])

    def test_c12_failed_transaction_leaves_session_usable(self) -> None:
        alice = self._login("alice")
        bob = self._login("bob")
        self.assertEqual(self.api.request("POST", "/bookings", json_body={"slot_id": 101}, token=alice)[0], 201)
        self.assertEqual(self.api.request("POST", "/bookings", json_body={"slot_id": 101}, token=bob)[0], 409)
        self.assertEqual(self.api.request("POST", "/bookings", json_body={"slot_id": 102}, token=bob)[0], 201)

    def test_c13_unexpected_persistence_failure_sanitized(self) -> None:
        if self.app is None:
            self.skipTest("Fault injection hook only runs in-process.")
        alice = self._login("alice")
        self.app.state.repo.fail_next_insert = True
        code, body = self.api.request("POST", "/bookings", json_body={"slot_id": 101}, token=alice)
        self.assertEqual(code, 500)
        self.assertEqual(body["error"]["code"], "internal_error")
        self.assertNotIn("Traceback", json.dumps(body))
        _, slots = self.api.request("GET", "/slots")
        self.assertTrue(next(s for s in slots["items"] if s["id"] == 101)["available"])

    def test_c14_demo_reset_and_login_disabled_in_production_profile(self) -> None:
        if self.app is None:
            self.skipTest("Production profile instantiation runs in-process.")
        from fastapi.testclient import TestClient
        from app import create_app

        with tempfile.TemporaryDirectory() as tmp:
            prod_app = create_app(db_path=str(Path(tmp) / "prod.sqlite3"), app_env="production")
            prod_client = TestClient(prod_app)
            self.assertEqual(prod_client.post("/_test/reset").status_code, 404)
            self.assertEqual(
                prod_client.post("/auth/login", json={"username": "alice", "password": "demo-password"}).status_code,
                403,
            )


class DatabaseConcurrencyIntegrationTests(unittest.TestCase):
    """Two-connection database-level proof of commit vs rollback under partial unique index."""

    def test_two_connections_commit_and_rollback_variants(self) -> None:
        from db import BookingRepository

        with tempfile.TemporaryDirectory() as tmp:
            db_file = Path(tmp) / "concurrency.sqlite3"
            repo = BookingRepository(db_file)

            # Variant 1: Transaction 1 holds uncommitted insert, then commits -> Transaction 2 gets IntegrityError
            c1_inserted = threading.Event()
            release_c1 = threading.Event()
            c2_result: list[str] = []

            def writer1_commit() -> None:
                c1 = sqlite3.connect(db_file, timeout=5.0, isolation_level=None)
                c1.execute("PRAGMA busy_timeout = 5000;")
                try:
                    c1.execute("BEGIN IMMEDIATE;")
                    c1.execute(
                        "INSERT INTO bookings (user_id, slot_id, created_at, cancelled_at) VALUES ('alice', 101, '2026-12-22T00:00:00Z', NULL);"
                    )
                    c1_inserted.set()
                    release_c1.wait(timeout=5)
                    c1.execute("COMMIT;")
                finally:
                    c1.close()

            def writer2() -> None:
                c1_inserted.wait(timeout=5)
                c2 = sqlite3.connect(db_file, timeout=5.0, isolation_level=None)
                c2.execute("PRAGMA busy_timeout = 5000;")
                try:
                    c2.execute("BEGIN IMMEDIATE;")
                    c2.execute(
                        "INSERT INTO bookings (user_id, slot_id, created_at, cancelled_at) VALUES ('bob', 101, '2026-12-22T00:00:00Z', NULL);"
                    )
                    c2.execute("COMMIT;")
                    c2_result.append("COMMITTED")
                except sqlite3.IntegrityError:
                    c2.execute("ROLLBACK;")
                    c2_result.append("UNIQUE_VIOLATION")
                finally:
                    c2.close()

            t1 = threading.Thread(target=writer1_commit)
            t2 = threading.Thread(target=writer2)
            t1.start()
            t2.start()
            c1_inserted.wait(timeout=5)
            release_c1.set()
            t1.join(timeout=5)
            t2.join(timeout=5)
            self.assertEqual(c2_result, ["UNIQUE_VIOLATION"])

            # Variant 2: Transaction 1 rolls back on slot 102 -> Transaction 2 succeeds
            c1_inserted.clear()
            release_c1.clear()
            c2_result.clear()

            def writer1_rollback() -> None:
                c1 = sqlite3.connect(db_file, timeout=5.0, isolation_level=None)
                c1.execute("PRAGMA busy_timeout = 5000;")
                try:
                    c1.execute("BEGIN IMMEDIATE;")
                    c1.execute(
                        "INSERT INTO bookings (user_id, slot_id, created_at, cancelled_at) VALUES ('alice', 102, '2026-12-22T00:00:00Z', NULL);"
                    )
                    c1_inserted.set()
                    release_c1.wait(timeout=5)
                    c1.execute("ROLLBACK;")
                finally:
                    c1.close()

            def writer2_slot102() -> None:
                c1_inserted.wait(timeout=5)
                c2 = sqlite3.connect(db_file, timeout=5.0, isolation_level=None)
                c2.execute("PRAGMA busy_timeout = 5000;")
                try:
                    c2.execute("BEGIN IMMEDIATE;")
                    c2.execute(
                        "INSERT INTO bookings (user_id, slot_id, created_at, cancelled_at) VALUES ('bob', 102, '2026-12-22T00:00:00Z', NULL);"
                    )
                    c2.execute("COMMIT;")
                    c2_result.append("COMMITTED")
                finally:
                    c2.close()

            t1 = threading.Thread(target=writer1_rollback)
            t2 = threading.Thread(target=writer2_slot102)
            t1.start()
            t2.start()
            c1_inserted.wait(timeout=5)
            release_c1.set()
            t1.join(timeout=5)
            t2.join(timeout=5)
            self.assertEqual(c2_result, ["COMMITTED"])

            self.assertEqual(len(repo.list_user_bookings("alice")), 1)
            self.assertEqual(len(repo.list_user_bookings("bob")), 1)


if __name__ == "__main__":
    unittest.main()
