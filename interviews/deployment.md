<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Deployment Interview Practice (6 Questions)

Back to [Interview Index](README.md) | [14-Day Sprint](../roadmap/interview-sprint-14-day.md)

## interview-deployment-63

- **Difficulty**: Core | **Milestone**: `M11`

**Question**: In the context of a Python full-stack booking service (Deployment), explain how you handle this core concept: How does this app get its DATABASE_URL in production?

**Follow-up**: What should the service do if its database configuration is incomplete at startup?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Deployment, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M11). Address the follow-up explicitly: What should the service do if its database configuration is incomplete at startup?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M11 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-deployment-64

- **Difficulty**: Core | **Milestone**: `M11`

**Question**: In the context of a Python full-stack booking service (Deployment), explain how you handle this core concept: Who serves your static files in production, and why not Django?

**Follow-up**: How do you keep an older page working while a new asset bundle rolls out?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Deployment, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M11). Address the follow-up explicitly: How do you keep an older page working while a new asset bundle rolls out?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M11 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-deployment-65

- **Difficulty**: Advanced | **Milestone**: `M11`

**Question**: In the context of a Python full-stack booking service (Deployment), explain how you handle this core concept: How many gunicorn workers, and why that number?

**Follow-up**: How does adding workers change your total database connection budget?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Deployment, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M11). Address the follow-up explicitly: How does adding workers change your total database connection budget?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M11 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-deployment-66

- **Difficulty**: Advanced | **Milestone**: `M11`

**Question**: In the context of a Python full-stack booking service (Deployment), explain how you handle this core concept: Deploy a migration that renames a column with no downtime.?

**Follow-up**: Which schema change would break rollback to the previous release?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Deployment, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M11). Address the follow-up explicitly: Which schema change would break rollback to the previous release?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M11 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-deployment-67

- **Difficulty**: Core | **Milestone**: `M11`

**Question**: In the context of a Python full-stack booking service (Deployment), explain how you handle this core concept: How does a merged pull request reach production?

**Follow-up**: Which test artifact should the release job consume to preserve build identity?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Deployment, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M11). Address the follow-up explicitly: Which test artifact should the release job consume to preserve build identity?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M11 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-deployment-68

- **Difficulty**: Advanced | **Milestone**: `M11`

**Question**: In the context of a Python full-stack booking service (Deployment), explain how you handle this core concept: The deploy is bad and users are affected. First five minutes?

**Follow-up**: How do you decide whether to roll back the code or roll forward a schema fix?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Deployment, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M11). Address the follow-up explicitly: How do you decide whether to roll back the code or roll forward a schema fix?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M11 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

