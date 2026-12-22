"""SQLite / PostgreSQL persistence layer for the FastAPI booking backend.

Enforces one active booking per slot at the database level via a partial unique
index:
    CREATE UNIQUE INDEX uq_active_booking_per_slot
    ON bookings (slot_id)
    WHERE cancelled_at IS NULL;
"""

from __future__ import annotations

import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator


class SlotNotFoundError(Exception):
    pass


class SlotClosedError(Exception):
    pass


class SlotTakenError(Exception):
    pass


class BookingNotFoundError(Exception):
    pass


SCHEMA_SQL = """
CREATE TABLE IF NOT EXISTS rooms (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    display_name TEXT
);

CREATE TABLE IF NOT EXISTS slots (
    id INTEGER PRIMARY KEY,
    room_id INTEGER NOT NULL REFERENCES rooms(id) ON DELETE RESTRICT,
    starts_at TEXT NOT NULL,
    ends_at TEXT NOT NULL,
    UNIQUE(room_id, starts_at)
);

CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL,
    slot_id INTEGER NOT NULL REFERENCES slots(id) ON DELETE RESTRICT,
    created_at TEXT NOT NULL,
    cancelled_at TEXT
);

CREATE UNIQUE INDEX IF NOT EXISTS uq_active_booking_per_slot
ON bookings (slot_id)
WHERE cancelled_at IS NULL;
"""

SEED_ROOMS = [
    (1, "A", "Room A (North)"),
    (2, "B", "Room B (South)"),
]

# Fixed future UTC slots (30-min boundaries) + one past slot for C04 slot_closed test.
SEED_SLOTS = [
    (100, 1, "2020-01-01T09:00:00Z", "2020-01-01T09:30:00Z"),  # Past slot
    (101, 1, "2030-01-02T09:00:00Z", "2030-01-02T09:30:00Z"),
    (102, 2, "2030-01-02T09:00:00Z", "2030-01-02T09:30:00Z"),
    (103, 1, "2030-01-02T09:30:00Z", "2030-01-02T10:00:00Z"),
    (104, 2, "2030-01-02T09:30:00Z", "2030-01-02T10:00:00Z"),
]


class BookingRepository:
    def __init__(self, db_path: str | Path, clock_iso: str | None = None) -> None:
        self.db_path = str(db_path)
        self.clock_iso = clock_iso
        self.fail_next_insert = False  # Test double hook for C13 fault injection
        self.init_and_seed(reset=False)

    def now_utc(self) -> datetime:
        if self.clock_iso:
            return datetime.fromisoformat(self.clock_iso.replace("Z", "+00:00"))
        return datetime.now(timezone.utc)

    @contextmanager
    def connect(self) -> Iterator[sqlite3.Connection]:
        conn = sqlite3.connect(self.db_path, timeout=10.0, isolation_level=None)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.execute("PRAGMA busy_timeout = 5000;")
        try:
            yield conn
        finally:
            conn.close()

    def init_and_seed(self, reset: bool = False) -> None:
        with self.connect() as conn:
            conn.execute("PRAGMA journal_mode = WAL;")
            conn.executescript(SCHEMA_SQL)
            if reset:
                conn.execute("DELETE FROM bookings;")
            # Idempotent seeding — never erases existing bookings on ordinary startup
            conn.executemany(
                "INSERT OR IGNORE INTO rooms (id, name, display_name) VALUES (?, ?, ?);",
                SEED_ROOMS,
            )
            conn.executemany(
                "INSERT OR IGNORE INTO slots (id, room_id, starts_at, ends_at) VALUES (?, ?, ?, ?);",
                SEED_SLOTS,
            )

    def list_slots(self, include_past: bool = False) -> list[dict[str, Any]]:
        now_str = self.now_utc().strftime("%Y-%m-%dT%H:%M:%SZ")
        with self.connect() as conn:
            rows = conn.execute(
                """
                SELECT
                    s.id,
                    r.name AS room,
                    s.starts_at,
                    CASE WHEN b.id IS NULL THEN 1 ELSE 0 END AS available
                FROM slots s
                JOIN rooms r ON r.id = s.room_id
                LEFT JOIN bookings b ON b.slot_id = s.id AND b.cancelled_at IS NULL
                WHERE (? = 1 OR s.starts_at > ?)
                ORDER BY s.starts_at ASC, s.id ASC;
                """,
                (1 if include_past else 0, now_str),
            ).fetchall()
        return [
            {
                "id": int(row["id"]),
                "room": str(row["room"]),
                "starts_at": str(row["starts_at"]),
                "available": bool(row["available"]),
            }
            for row in rows
        ]

    def create_booking(self, user_id: str, slot_id: int) -> dict[str, Any]:
        if self.fail_next_insert:
            self.fail_next_insert = False
            raise RuntimeError("Simulated persistence failure")

        now_dt = self.now_utc()
        now_str = now_dt.strftime("%Y-%m-%dT%H:%M:%SZ")

        with self.connect() as conn:
            try:
                conn.execute("BEGIN IMMEDIATE;")
                slot_row = conn.execute(
                    "SELECT id, starts_at FROM slots WHERE id = ?;",
                    (slot_id,),
                ).fetchone()
                if slot_row is None:
                    conn.execute("ROLLBACK;")
                    raise SlotNotFoundError(f"Slot {slot_id} not found")

                starts_dt = datetime.fromisoformat(str(slot_row["starts_at"]).replace("Z", "+00:00"))
                if starts_dt <= now_dt:
                    conn.execute("ROLLBACK;")
                    raise SlotClosedError("Slot is in the past")

                cursor = conn.execute(
                    "INSERT INTO bookings (user_id, slot_id, created_at, cancelled_at) VALUES (?, ?, ?, NULL);",
                    (user_id, slot_id, now_str),
                )
                booking_id = int(cursor.lastrowid)
                conn.execute("COMMIT;")
                return {"id": booking_id, "slot_id": slot_id, "status": "active"}
            except sqlite3.IntegrityError as exc:
                conn.execute("ROLLBACK;")
                msg = str(exc).lower()
                if "unique" in msg or "uq_active_booking_per_slot" in msg or "bookings.slot_id" in msg:
                    raise SlotTakenError("This slot has already been booked.") from exc
                raise
            except Exception:
                if conn.in_transaction:
                    conn.execute("ROLLBACK;")
                raise

    def list_user_bookings(self, user_id: str) -> list[dict[str, Any]]:
        with self.connect() as conn:
            rows = conn.execute(
                """
                SELECT b.id, b.slot_id, r.name AS room, s.starts_at
                FROM bookings b
                JOIN slots s ON s.id = b.slot_id
                JOIN rooms r ON r.id = s.room_id
                WHERE b.user_id = ? AND b.cancelled_at IS NULL
                ORDER BY b.id ASC;
                """,
                (user_id,),
            ).fetchall()
        return [
            {
                "id": int(row["id"]),
                "slot_id": int(row["slot_id"]),
                "room": str(row["room"]),
                "starts_at": str(row["starts_at"]),
                "status": "active",
            }
            for row in rows
        ]

    def cancel_booking(self, user_id: str, booking_id: int) -> None:
        now_str = self.now_utc().strftime("%Y-%m-%dT%H:%M:%SZ")
        with self.connect() as conn:
            conn.execute("BEGIN IMMEDIATE;")
            row = conn.execute(
                "SELECT id, user_id, cancelled_at FROM bookings WHERE id = ?;",
                (booking_id,),
            ).fetchone()
            if row is None or str(row["user_id"]) != user_id:
                conn.execute("ROLLBACK;")
                raise BookingNotFoundError("Booking not found.")
            if row["cancelled_at"] is None:
                conn.execute(
                    "UPDATE bookings SET cancelled_at = ? WHERE id = ? AND user_id = ? AND cancelled_at IS NULL;",
                    (now_str, booking_id, user_id),
                )
            conn.execute("COMMIT;")

    def delete_room(self, room_id: int) -> None:
        """Refuse to delete a room with active reservations without breaking referential integrity."""
        with self.connect() as conn:
            conn.execute("BEGIN IMMEDIATE;")
            active = conn.execute(
                """
                SELECT COUNT(*) AS cnt
                FROM bookings b
                JOIN slots s ON s.id = b.slot_id
                WHERE s.room_id = ? AND b.cancelled_at IS NULL;
                """,
                (room_id,),
            ).fetchone()
            if active and int(active["cnt"]) > 0:
                conn.execute("ROLLBACK;")
                raise SlotTakenError("Cannot delete a room with active bookings.")
            conn.execute("DELETE FROM slots WHERE room_id = ?;", (room_id,))
            conn.execute("DELETE FROM rooms WHERE id = ?;", (room_id,))
            conn.execute("COMMIT;")


def default_db_path() -> Path:
    env_path = os.environ.get("FASTAPI_BOOKING_DB")
    if env_path:
        return Path(env_path)
    return Path(__file__).resolve().parent / "booking_fastapi.sqlite3"
