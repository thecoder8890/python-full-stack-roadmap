# Shared Booking API Contract (DRF & FastAPI)

Both implementations in [`../drf/`](../drf/) and [`../fastapi/`](../fastapi/) implement this exact HTTP and data contract against independent databases so the same black-box test suite (`test_contract.py`) runs unchanged against either base URL (`/drf` or `/fastapi`).

## 1. Domain Scope & Data Model

- **Room**: `id` (int), `name` (str, unique), `display_name` (optional str).
- **Slot**: `id` (int), `room_id` (FK -> Room), `starts_at` (ISO-8601 UTC), `ends_at` (ISO-8601 UTC). Fixed 30-minute UTC boundaries, unique `(room_id, starts_at)`, positive duration (`ends_at > starts_at`). Pre-created slots; arbitrary overlapping intervals are explicitly out of scope.
- **Booking**: `id` (int), `user_id` (str), `slot_id` (FK -> Slot), `created_at` (UTC), `cancelled_at` (nullable UTC). Active booking has `cancelled_at IS NULL`. Cancellation sets `cancelled_at` and preserves history.

### Database-Enforced Concurrency Invariant

Preflight `SELECT` availability checks improve feedback but cannot enforce uniqueness under concurrent requests. Both backends enforce one active booking per slot in the database:

```sql
CREATE UNIQUE INDEX uq_active_booking_per_slot
ON bookings (slot_id)
WHERE cancelled_at IS NULL;
```

- **PostgreSQL / SQLite**: Partial unique index (`WHERE cancelled_at IS NULL`).
- **Django ORM**: `models.UniqueConstraint(fields=["slot"], condition=models.Q(cancelled_at__isnull=True), name="uq_active_booking_per_slot")`.
- Only the expected unique-constraint violation is translated to HTTP `409` (`slot_taken`) after a clean transaction rollback. Unrelated database errors return a sanitized `500` (`internal_error`).

## 2. Authentication & Local Demo Safety

- Demo login (`POST /auth/login` with `{"username": "alice", "password": "demo-password"}`) issues a bearer token stored in memory in the browser UI.
- Demo credentials and `POST /_test/reset` are **disabled** when `APP_ENV=production` (the server refuses to expose demo auth/reset in production mode).
- Protected endpoints require `Authorization: Bearer <token>`. Missing or invalid credentials return `401`.

## 3. Endpoints & Normalized Responses

### `GET /slots` (Public)
Returns `200` with upcoming and seeded slots ordered by `(starts_at, id)`. Never reveals booking owner identity.
```json
{
  "items": [
    {"id": 101, "room": "A", "starts_at": "2030-01-02T09:00:00Z", "available": true}
  ]
}
```

### `POST /bookings` (Authenticated)
Request body: `{"slot_id": 101}` (unknown properties such as `owner` or `user_id` are rejected with `422 invalid_input`).
- `201 Created`: `{"id": 501, "slot_id": 101, "status": "active"}`
- `400 Bad Request`: `{"error": {"code": "invalid_json", "message": "Malformed JSON request body."}}`
- `401 Unauthorized`: `{"error": {"code": "unauthorized", "message": "Authentication credentials were not provided or are invalid."}}`
- `404 Not Found`: `{"error": {"code": "not_found", "message": "Slot not found."}}`
- `409 Conflict` (already active): `{"error": {"code": "slot_taken", "message": "This slot has already been booked."}}`
- `409 Conflict` (slot in the past): `{"error": {"code": "slot_closed", "message": "This slot is in the past and cannot be booked."}}`
- `422 Unprocessable Entity`: `{"error": {"code": "invalid_input", "message": "..."}}`

**Combined-error priority**: Authentication (`401`) -> JSON syntax (`400`) -> Schema/type/unknown fields (`422`) -> Resource existence (`404`) -> Business/concurrency rules (`409`).

### `GET /bookings` (Authenticated)
Returns `200` with only the authenticated user's active bookings ordered deterministically by `(id)`:
```json
{
  "items": [
    {"id": 501, "slot_id": 101, "room": "A", "starts_at": "2030-01-02T09:00:00Z", "status": "active"}
  ]
}
```

### `DELETE /bookings/{id}` (Authenticated)
- Owner cancels active booking -> `204 No Content` (empty body).
- Owner repeats `DELETE /bookings/{id}` -> `204 No Content` (idempotent; no duplicate transition).
- Missing ID **or** booking belonging to another user -> identical `404` `{"error": {"code": "not_found", "message": "Booking not found."}}` to avoid disclosing whether another user's booking ID exists.
- Cancelled slot immediately becomes available again for a new booking with a new ID; retrying the old cancellation ID cannot cancel the new booking.

## 4. Contract Test Matrix (C01–C14)

All 14 contract scenarios live in [`test_contract.py`](test_contract.py):
- **C01**: Anonymous `GET /slots` returns deterministic order without user fields.
- **C02**: Anonymous `POST /bookings` returns `401` without inserting a row.
- **C03**: Successful `POST /bookings` appears in owner's `GET /bookings` and marks slot `available=false`.
- **C04**: Unknown (`404`), malformed JSON (`400`), invalid type (`422`), and past slot (`409 slot_closed`) return distinct outcomes.
- **C05**: Extra `owner` / `user_id` field is rejected with `422` and no row is inserted.
- **C06**: Two authenticated clients race on one free slot via a `threading.Barrier`; exactly one gets `201` and one gets `409`, verified by independent reads.
- **C07**: Simultaneous bookings for separate rooms (`A` and `B`) at the same timestamp both succeed.
- **C08**: Second user sees empty personal list and gets `404` attempting to cancel first user's booking.
- **C09**: Owner cancels twice -> both `204`, single transition.
- **C10**: Second user books released slot -> `201` with a new booking ID.
- **C11**: Retrying old booking ID cancellation cannot affect the new booking.
- **C12**: Failed transaction leaves DB session clean for a subsequent valid request.
- **C13**: Simulated unexpected persistence failure returns sanitized `500` and no false confirmation.
- **C14**: Demo reset is explicit, isolated, and disabled outside local/test profile.
