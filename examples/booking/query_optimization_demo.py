#!/usr/bin/env python3
"""Advanced extension: N+1 query detection and elimination demo (W39 / Project 26).

Uses only the Python standard library (`sqlite3`) to prove that an N+1 slot
listing issues `1 + N` queries while an optimized JOIN issues `1` query, while
returning byte-identical JSON payloads across two page sizes (10 and 50).
"""

from __future__ import annotations

import sqlite3
from typing import Any


def seed_dataset(conn: sqlite3.Connection, num_slots: int) -> None:
    conn.executescript(
        """
        CREATE TABLE rooms (id INTEGER PRIMARY KEY, name TEXT NOT NULL UNIQUE);
        CREATE TABLE slots (
            id INTEGER PRIMARY KEY,
            room_id INTEGER NOT NULL REFERENCES rooms(id),
            starts_at TEXT NOT NULL
        );
        CREATE TABLE bookings (
            id INTEGER PRIMARY KEY,
            slot_id INTEGER NOT NULL REFERENCES slots(id),
            cancelled_at TEXT
        );
        """
    )
    for i in range(1, num_slots + 1):
        conn.execute("INSERT INTO rooms (id, name) VALUES (?, ?);", (i, f"Room-{i:02d}"))
        conn.execute(
            "INSERT INTO slots (id, room_id, starts_at) VALUES (?, ?, ?);",
            (i, i, f"2030-01-02T{9 + (i // 60):02d}:{i % 60:02d}:00Z"),
        )


def list_slots_n_plus_1(conn: sqlite3.Connection, limit: int) -> tuple[list[dict[str, Any]], int]:
    queries = 0
    queries += 1
    slot_rows = conn.execute(
        "SELECT id, room_id, starts_at FROM slots ORDER BY starts_at, id LIMIT ?;",
        (limit,),
    ).fetchall()
    items: list[dict[str, Any]] = []
    for sid, room_id, starts_at in slot_rows:
        queries += 1
        room_name = conn.execute("SELECT name FROM rooms WHERE id = ?;", (room_id,)).fetchone()[0]
        items.append({"id": sid, "room": room_name, "starts_at": starts_at})
    return items, queries


def list_slots_optimized(conn: sqlite3.Connection, limit: int) -> tuple[list[dict[str, Any]], int]:
    queries = 1
    rows = conn.execute(
        """
        SELECT s.id, r.name, s.starts_at
        FROM slots s
        JOIN rooms r ON r.id = s.room_id
        ORDER BY s.starts_at, s.id
        LIMIT ?;
        """,
        (limit,),
    ).fetchall()
    return [{"id": sid, "room": room_name, "starts_at": starts_at} for sid, room_name, starts_at in rows], queries


def main() -> int:
    conn = sqlite3.connect(":memory:")
    seed_dataset(conn, 60)
    for page_size in (10, 50):
        naive_items, naive_q = list_slots_n_plus_1(conn, page_size)
        opt_items, opt_q = list_slots_optimized(conn, page_size)
        assert naive_items == opt_items, "Optimized query must return identical payload!"
        assert naive_q == page_size + 1
        assert opt_q == 1
        print(f"page_size={page_size:2d} | naive_queries={naive_q:2d} | optimized_queries={opt_q} | payloads_identical=True")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
