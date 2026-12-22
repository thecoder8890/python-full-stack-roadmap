<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Testing Interview Practice (3 Questions)

Back to [Interview Index](README.md) | [14-Day Sprint](../roadmap/interview-sprint-14-day.md)

## interview-testing-74

- **Difficulty**: Core | **Milestone**: `M03`

**Question**: In the context of a Python full-stack booking service (Testing), explain how you handle this core concept: What would you test in this view, and what would you not?

**Follow-up**: Which behavior deserves an integration test instead of a mocked unit test?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Testing, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M03). Address the follow-up explicitly: Which behavior deserves an integration test instead of a mocked unit test?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M03 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-testing-75

- **Difficulty**: Core | **Milestone**: `M03`

**Question**: In the context of a Python full-stack booking service (Testing), explain how you handle this core concept: Your tests pass locally and fail in CI. Why?

**Follow-up**: How would you isolate an order-dependent failure and make it reproducible?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Testing, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M03). Address the follow-up explicitly: How would you isolate an order-dependent failure and make it reproducible?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M03 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-testing-76

- **Difficulty**: Core | **Milestone**: `M03`

**Question**: In the context of a Python full-stack booking service (Testing), explain how you handle this core concept: How do you test code that calls a third-party API?

**Follow-up**: What should a test double do for a timeout followed by a valid response?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Testing, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M03). Address the follow-up explicitly: What should a test double do for a timeout followed by a valid response?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M03 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

