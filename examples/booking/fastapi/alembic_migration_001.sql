-- PostgreSQL migration equivalent for FastAPI / Alembic
CREATE TABLE IF NOT EXISTS rooms (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    display_name TEXT
);

CREATE TABLE IF NOT EXISTS slots (
    id INTEGER PRIMARY KEY,
    room_id INTEGER NOT NULL REFERENCES rooms(id) ON DELETE RESTRICT,
    starts_at TIMESTAMPTZ NOT NULL,
    ends_at TIMESTAMPTZ NOT NULL,
    CHECK (ends_at > starts_at),
    UNIQUE (room_id, starts_at)
);

CREATE TABLE IF NOT EXISTS bookings (
    id BIGSERIAL PRIMARY KEY,
    user_id TEXT NOT NULL,
    slot_id INTEGER NOT NULL REFERENCES slots(id) ON DELETE RESTRICT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    cancelled_at TIMESTAMPTZ NULL
);

-- Core concurrency invariant: at most one active booking per slot
CREATE UNIQUE INDEX IF NOT EXISTS uq_active_booking_per_slot
ON bookings (slot_id)
WHERE cancelled_at IS NULL;
