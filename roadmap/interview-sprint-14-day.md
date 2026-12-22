<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# 14-Day Interview Sprint

Assumes familiarity with at least one Python web framework. This sprint focuses on high-signal backend failure modes and does not claim to cover every interview question.

**Daily protocol**: Pick 3 questions from the day's category, answer out loud without notes, compare against the explanation, complete the practical exercise, and record your weakest point. Repeat missed questions two days later.

| Day | Topic | Daily Practical Exercise |
| --- | --- | --- |
| Day 01 | Mutability, references and functions | Repair a shared mutable default argument and prove isolation with a regression test. |
| Day 02 | Iterators, context managers and concurrency | Stream a large CSV fixture with a generator and verify cleanup on exception. |
| Day 03 | Request lifecycle and middleware | Diagram one failing request showing where middleware short-circuits and what cleanup runs. |
| Day 04 | ORM evaluation and joins | Eliminate repeated queries on slot listing and assert bounded query counts at two page sizes. |
| Day 05 | Serializers and object permissions | Prove list queryset isolation independently of object-level permission checks. |
| Day 06 | Async execution and dependencies | Override a blocking dependency in a FastAPI test and verify teardown restores defaults. |
| Day 07 | Relational modeling | Explain the partial unique index for active reservations and how cancellation releases the slot. |
| Day 08 | Indexes and pagination | Implement deterministic keyset pagination when multiple bookings share the same timestamp. |
| Day 09 | Browser behavior | Trace an authenticated fetch request, CORS preflight, and 409 conflict UI recovery. |
| Day 10 | Job delivery | Handle a duplicate confirmation event after worker failure using a stable event ID. |
| Day 11 | Defensive configuration | Audit a synthetic production config for DEBUG, cookies, CORS, and redacted secret errors. |
| Day 12 | Operations | Rehearse an expand-and-contract migration rollback without breaking older readers. |
| Day 13 | System design | Defend a reservation surge architecture naming the source of truth and bottleneck. |
| Day 14 | Mixed mock | Repeat your three weakest answers without notes and record concrete next exercises. |

Continue to [All 76 Interview Prompts](../interviews/README.md) | [Mock A (Coding)](../interviews/mock-a-coding.md) | [Mock B (System Design)](../interviews/mock-b-system-design.md)
