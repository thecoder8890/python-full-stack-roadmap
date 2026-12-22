<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Architecture Interview Practice (5 Questions)

Back to [Interview Index](README.md) | [14-Day Sprint](../roadmap/interview-sprint-14-day.md)

## interview-architecture-69

- **Difficulty**: Core | **Milestone**: `M13`

**Question**: In the context of a Python full-stack booking service (Architecture), explain how you handle this core concept: Design a URL shortener.?

**Follow-up**: How do collisions, expired links and click reporting affect your shortener design?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Architecture, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M13). Address the follow-up explicitly: How do collisions, expired links and click reporting affect your shortener design?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M13 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-architecture-70

- **Difficulty**: Core | **Milestone**: `M13`

**Question**: In the context of a Python full-stack booking service (Architecture), explain how you handle this core concept: Your app works on one server. Now run five.?

**Follow-up**: What state prevents a second replica from serving an arbitrary request?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Architecture, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M13). Address the follow-up explicitly: What state prevents a second replica from serving an arbitrary request?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M13 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-architecture-71

- **Difficulty**: Advanced | **Milestone**: `M13`

**Question**: In the context of a Python full-stack booking service (Architecture), explain how you handle this core concept: Should we split this into microservices?

**Follow-up**: Which operational cost would you accept to gain independent deployment?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Architecture, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M13). Address the follow-up explicitly: Which operational cost would you accept to gain independent deployment?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M13 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-architecture-72

- **Difficulty**: Advanced | **Milestone**: `M13`

**Question**: In the context of a Python full-stack booking service (Architecture), explain how you handle this core concept: How do you keep tenant data separated in a B2B SaaS?

**Follow-up**: How could a missing tenant ID in a cache key undermine correct database filtering?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Architecture, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M13). Address the follow-up explicitly: How could a missing tenant ID in a cache key undermine correct database filtering?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M13 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-architecture-73

- **Difficulty**: Advanced | **Milestone**: `M13`

**Question**: In the context of a Python full-stack booking service (Architecture), explain how you handle this core concept: How do you handle a 10x traffic spike?

**Follow-up**: Which signal would you check first before adding more application replicas?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Architecture, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M13). Address the follow-up explicitly: Which signal would you check first before adding more application replicas?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M13 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

