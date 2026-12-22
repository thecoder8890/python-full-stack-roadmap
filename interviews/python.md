<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Python Interview Practice (12 Questions)

Back to [Interview Index](README.md) | [14-Day Sprint](../roadmap/interview-sprint-14-day.md)

## interview-python-5

- **Difficulty**: Foundation | **Milestone**: `M01`

**Question**: In the context of a Python full-stack booking service (Python), explain how you handle this core concept: Explain the difference between a list and a tuple, and when you would use each.?

**Follow-up**: Can a tuple contain a list that changes, and what happens if you use that tuple as a dictionary key?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Python, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M01). Address the follow-up explicitly: Can a tuple contain a list that changes, and what happens if you use that tuple as a dictionary key?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M01 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-python-6

- **Difficulty**: Core | **Milestone**: `M01`

**Question**: In the context of a Python full-stack booking service (Python), explain how you handle this core concept: What is a decorator? Write one that logs execution time.?

**Follow-up**: How would you capture elapsed time even when the wrapped function raises an exception?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Python, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M01). Address the follow-up explicitly: How would you capture elapsed time even when the wrapped function raises an exception?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M01 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-python-7

- **Difficulty**: Foundation | **Milestone**: `M01`

**Question**: In the context of a Python full-stack booking service (Python), explain how you handle this core concept: Explain *args and **kwargs.?

**Follow-up**: How do you preserve keyword-only arguments while forwarding a call?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Python, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M01). Address the follow-up explicitly: How do you preserve keyword-only arguments while forwarding a call?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M01 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-python-8

- **Difficulty**: Core | **Milestone**: `M01`

**Question**: In the context of a Python full-stack booking service (Python), explain how you handle this core concept: What is the GIL and how does it affect concurrency?

**Follow-up**: How does your answer change by interpreter build and by CPU-bound versus I/O-bound workload?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Python, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M01). Address the follow-up explicitly: How does your answer change by interpreter build and by CPU-bound versus I/O-bound workload?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M01 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-python-9

- **Difficulty**: Core | **Milestone**: `M01`

**Question**: In the context of a Python full-stack booking service (Python), explain how you handle this core concept: When would you use async/await, and when does it not help?

**Follow-up**: What happens to other requests when an async route calls a blocking library?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Python, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M01). Address the follow-up explicitly: What happens to other requests when an async route calls a blocking library?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M01 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-python-10

- **Difficulty**: Core | **Milestone**: `M01`

**Question**: In the context of a Python full-stack booking service (Python), explain how you handle this core concept: Explain generators and why they matter for memory.?

**Follow-up**: How would you demonstrate that consuming an iterator a second time gives different results?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Python, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M01). Address the follow-up explicitly: How would you demonstrate that consuming an iterator a second time gives different results?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M01 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-python-11

- **Difficulty**: Core | **Milestone**: `M01`

**Question**: In the context of a Python full-stack booking service (Python), explain how you handle this core concept: What is a context manager? Write one.?

**Follow-up**: What should your context manager return when it must allow an exception to propagate?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Python, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M01). Address the follow-up explicitly: What should your context manager return when it must allow an exception to propagate?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M01 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-python-12

- **Difficulty**: Core | **Milestone**: `M01`

**Question**: In the context of a Python full-stack booking service (Python), explain how you handle this core concept: Explain shallow versus deep copy with a gotcha.?

**Follow-up**: Which nested object is still shared after a shallow copy of a booking payload?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Python, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M01). Address the follow-up explicitly: Which nested object is still shared after a shallow copy of a booking payload?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M01 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-python-13

- **Difficulty**: Foundation | **Milestone**: `M01`

**Question**: In the context of a Python full-stack booking service (Python), explain how you handle this core concept: What is the difference between __str__ and __repr__?

**Follow-up**: Where should validation go if construction may return a cached object?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Python, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M01). Address the follow-up explicitly: Where should validation go if construction may return a cached object?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M01 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-python-14

- **Difficulty**: Core | **Milestone**: `M01`

**Question**: In the context of a Python full-stack booking service (Python), explain how you handle this core concept: Why is a mutable default argument dangerous?

**Follow-up**: How would a regression test expose state shared across two independent calls?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Python, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M01). Address the follow-up explicitly: How would a regression test expose state shared across two independent calls?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M01 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-python-15

- **Difficulty**: Foundation | **Milestone**: `M01`

**Question**: In the context of a Python full-stack booking service (Python), explain how you handle this core concept: How do you manage dependencies across environments?

**Follow-up**: How do you recover a reproducible environment when a transitive dependency changes?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Python, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M01). Address the follow-up explicitly: How do you recover a reproducible environment when a transitive dependency changes?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M01 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-python-16

- **Difficulty**: Advanced | **Milestone**: `M01`

**Question**: In the context of a Python full-stack booking service (Python), explain how you handle this core concept: How would you speed up this slow Python function?

**Follow-up**: What baseline would distinguish slow SQL from Python CPU time?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Python, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M01). Address the follow-up explicitly: What baseline would distinguish slow SQL from Python CPU time?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M01 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

