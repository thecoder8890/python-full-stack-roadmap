<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Async & Jobs Interview Practice (4 Questions)

Back to [Interview Index](README.md) | [14-Day Sprint](../roadmap/interview-sprint-14-day.md)

## interview-async-jobs-53

- **Difficulty**: Core | **Milestone**: `M09`

**Question**: In the context of a Python full-stack booking service (Async & Jobs), explain how you handle this core concept: The email send is slowing signup. Fix it.?

**Follow-up**: What should happen if the database commits but the broker is unavailable?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Async & Jobs, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M09). Address the follow-up explicitly: What should happen if the database commits but the broker is unavailable?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M09 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-async-jobs-54

- **Difficulty**: Core | **Milestone**: `M09`

**Question**: In the context of a Python full-stack booking service (Async & Jobs), explain how you handle this core concept: Your Celery task ran twice. Is your data now wrong?

**Follow-up**: Where do you store a stable event identifier so replay remains safe after restart?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Async & Jobs, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M09). Address the follow-up explicitly: Where do you store a stable event identifier so replay remains safe after restart?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M09 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-async-jobs-55

- **Difficulty**: Advanced | **Milestone**: `M09`

**Question**: In the context of a Python full-stack booking service (Async & Jobs), explain how you handle this core concept: How do you handle a task that keeps failing?

**Follow-up**: Which failures should stop immediately and which should use bounded retries?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Async & Jobs, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M09). Address the follow-up explicitly: Which failures should stop immediately and which should use bounded retries?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M09 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-async-jobs-56

- **Difficulty**: Advanced | **Milestone**: `M09`

**Question**: In the context of a Python full-stack booking service (Async & Jobs), explain how you handle this core concept: How would you add live notifications?

**Follow-up**: How does a reconnecting client discover notifications it missed?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Async & Jobs, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M09). Address the follow-up explicitly: How does a reconnecting client discover notifications it missed?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M09 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

