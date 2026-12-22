<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Mock B: 60-Minute System Design Interview

## Timing & Structure

1. **0–5 min**: Scope fixed 30-minute UTC slots vs arbitrary time ranges.
2. **5–15 min**: Relational schema (`rooms`, `slots`, `bookings` with `cancelled_at`).
3. **15–25 min**: REST API contract (`GET /slots`, `POST /bookings`, `DELETE /bookings/{id}`, normalized errors).
4. **25–40 min**: Concurrency invariant — PostgreSQL partial unique index on `(slot_id) WHERE cancelled_at IS NULL`, rollback behavior, 409 conflict.
5. **40–50 min**: Operational failures — DB down, worker crash before ack, stale cache hit.
6. **50–60 min**: Trade-offs — DRF vs FastAPI, monolith vs worker separation, explicit capacity assumptions.

## Scoring Rubric (0–3 per stage)

- **0**: No answer or fundamentally incorrect.
- **1**: Identifies the right concept.
- **2**: Applies it correctly to the booking domain.
- **3**: Supplies concrete evidence (SQL constraint, test, or failure mode) and states an explicit limitation.

For your lowest-scoring stage, complete the matching contract test in [`examples/booking/contract/CONTRACT.md`](../examples/booking/contract/CONTRACT.md).
