# Optional Advanced Project: MCP Booking Server

- **Status**: `brief` (unexecuted optional 2026 extension)
- **Prerequisite**: Complete [DRF Booking API](../drf-booking-api/README.md) or [FastAPI Booking API](../fastapi-booking-api/README.md) with PostgreSQL partial unique index and bearer-token auth.

## User Problem & Architecture

Expose the shared booking REST contract (`GET /slots`, `POST /bookings`, `DELETE /bookings/{id}`) as a Model Context Protocol (MCP) server using **FastMCP** (`fastmcp`) so AI agents and MCP clients can inspect availability, reserve slots, and cancel reservations safely without bypassing database invariants or auth scoping.

- **Tool 1**: `list_slots()` -> calls `GET /slots`
- **Tool 2**: `create_booking(slot_id: int)` -> calls `POST /bookings` with caller's bearer token
- **Tool 3**: `cancel_booking(booking_id: int)` -> calls `DELETE /bookings/{id}` with caller's bearer token

## Acceptance Criteria (Given / When / Then)

1. **List slots**: Given 4 open seeded slots, When an MCP client calls `list_slots()`, Then it returns the ordered slot list without owner PII.
2. **Happy-path reservation**: Given an authenticated caller and free slot `101`, When `create_booking(slot_id=101)` runs, Then the API returns `201` and the tool returns `{id, slot_id, status: "active"}`.
3. **409 Conflict race**: Given slot `101` is already booked by Alice, When Bob calls `create_booking(slot_id=101)`, Then the tool returns structured `{"error": "slot_taken", "status": 409, "retryable": false}` without crashing or leaking Alice's identity.
4. **Auth scoping (401 / 404)**: Given an unauthenticated call or Bob trying to cancel Alice's booking, Then no row is mutated and the tool maps `401` / `404` cleanly.

## Honest Portfolio Bullet Template

- *Built a typed Model Context Protocol (MCP) server in Python (`fastmcp`, `httpx`) wrapping the FastAPI/DRF booking API, mapping `409 slot_taken` conflicts and `401`/`404` auth-scoping errors into structured tool responses backed by automated integration tests.*

Back to [All Projects](../README.md)
