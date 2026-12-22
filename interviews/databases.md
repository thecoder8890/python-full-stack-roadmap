<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Databases Interview Practice (8 Questions)

Back to [Interview Index](README.md) | [14-Day Sprint](../roadmap/interview-sprint-14-day.md)

## interview-databases-39

- **Difficulty**: Core | **Milestone**: `M04`

**Question**: A booking endpoint checks availability and then inserts a row. Two requests pass the check simultaneously. Explain the failure and the fix.

**Follow-up**: Which constraint prevents an impossible reservation even if application checks are skipped?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Both requests can read the same free slot before either transaction writes. Enforce one active booking per slot in the database, commit the winner, roll back the losing transaction, translate that specific constraint violation to HTTP 409, and refresh the UI.

**Deeper reasoning**: Under ordinary Read Committed isolation, wrapping a SELECT check and INSERT in a transaction does not make concurrent reads mutually exclusive. A PostgreSQL partial unique index on (slot_id) WHERE cancelled_at IS NULL enforces the invariant atomically while keeping cancelled history. Separate slots with arbitrary overlapping time ranges require an exclusion constraint instead.

**Common wrong answer**: Disabling the Submit button in the browser limits one user's double-click, not two independent users or API clients.

**Practical exercise**: Run `examples/booking/contract/test_contract.py` (test C06) using two independent connections and verify the rollback variant.

**Scoring guide**: 1 pt: explains the read-then-write race; 1 pt: names a durable DB constraint; 1 pt: handles rollback + 409; 1 pt: proposes a two-connection test.

</details>

## interview-databases-40

- **Difficulty**: Core | **Milestone**: `M04`

**Question**: In the context of a Python full-stack booking service (Databases), explain how you handle this core concept: Write a query for the top three orders per customer.?

**Follow-up**: How should ties for third place affect the result and the selected window function?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Databases, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M04). Address the follow-up explicitly: How should ties for third place affect the result and the selected window function?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M04 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-databases-41

- **Difficulty**: Advanced | **Milestone**: `M04`

**Question**: In the context of a Python full-stack booking service (Databases), explain how you handle this core concept: This query is slow. Here is the EXPLAIN output.?

**Follow-up**: What evidence would show that inaccurate row estimates caused a poor plan?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Databases, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M04). Address the follow-up explicitly: What evidence would show that inaccurate row estimates caused a poor plan?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M04 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-databases-42

- **Difficulty**: Advanced | **Milestone**: `M04`

**Question**: In the context of a Python full-stack booking service (Databases), explain how you handle this core concept: Two users buy the last item simultaneously. What happens?

**Follow-up**: How would the losing transaction behave if the first writer rolled back?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Databases, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M04). Address the follow-up explicitly: How would the losing transaction behave if the first writer rolled back?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M04 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-databases-43

- **Difficulty**: Core | **Milestone**: `M04`

**Question**: In the context of a Python full-stack booking service (Databases), explain how you handle this core concept: When would you drop out of the ORM into raw SQL?

**Follow-up**: How would you bind parameters and confirm identical results for an ORM replacement?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Databases, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M04). Address the follow-up explicitly: How would you bind parameters and confirm identical results for an ORM replacement?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M04 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-databases-44

- **Difficulty**: Core | **Milestone**: `M04`

**Question**: In the context of a Python full-stack booking service (Databases), explain how you handle this core concept: Explain database indexes and their cost.?

**Follow-up**: Which write overhead could make a seemingly useful index a poor trade?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Databases, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M04). Address the follow-up explicitly: Which write overhead could make a seemingly useful index a poor trade?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M04 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-databases-45

- **Difficulty**: Core | **Milestone**: `M04`

**Question**: In the context of a Python full-stack booking service (Databases), explain how you handle this core concept: PostgreSQL or MongoDB here? Defend it.?

**Follow-up**: Which access pattern would justify changing your original database selection?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Databases, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M04). Address the follow-up explicitly: Which access pattern would justify changing your original database selection?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M04 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-databases-46

- **Difficulty**: Core | **Milestone**: `M04`

**Question**: In the context of a Python full-stack booking service (Databases), explain how you handle this core concept: Cursor or offset pagination? Explain the trade-off.?

**Follow-up**: How do you encode a stable cursor when timestamps repeat?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Databases, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M04). Address the follow-up explicitly: How do you encode a stable cursor when timestamps repeat?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M04 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

