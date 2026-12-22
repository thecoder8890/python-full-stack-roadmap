<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Django Interview Practice (12 Questions)

Back to [Interview Index](README.md) | [14-Day Sprint](../roadmap/interview-sprint-14-day.md)

## interview-django-17

- **Difficulty**: Core | **Milestone**: `M05`

**Question**: In the context of a Python full-stack booking service (Django), explain how you handle this core concept: Walk me through the Django request/response cycle.?

**Follow-up**: At what point can middleware short-circuit a request and which cleanup still runs?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Django, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M05). Address the follow-up explicitly: At what point can middleware short-circuit a request and which cleanup still runs?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M05 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-django-18

- **Difficulty**: Core | **Milestone**: `M05`

**Question**: In the context of a Python full-stack booking service (Django), explain how you handle this core concept: What is the N+1 query problem? Show me one and fix it.?

**Follow-up**: How would you assert a bounded query count as the number of rooms grows?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Django, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M05). Address the follow-up explicitly: How would you assert a bounded query count as the number of rooms grows?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M05 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-django-19

- **Difficulty**: Core | **Milestone**: `M05`

**Question**: In the context of a Python full-stack booking service (Django), explain how you handle this core concept: Explain select_related versus prefetch_related.?

**Follow-up**: Which loading strategy suits one room per slot and which suits many slots per room?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Django, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M05). Address the follow-up explicitly: Which loading strategy suits one room per slot and which suits many slots per room?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M05 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-django-20

- **Difficulty**: Core | **Milestone**: `M05`

**Question**: In the context of a Python full-stack booking service (Django), explain how you handle this core concept: When would you use a class-based view, and when would you not?

**Follow-up**: When does a simple function make a permission check easier to review?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Django, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M05). Address the follow-up explicitly: When does a simple function make a permission check easier to review?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M05 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-django-21

- **Difficulty**: Core | **Milestone**: `M05`

**Question**: In the context of a Python full-stack booking service (Django), explain how you handle this core concept: Why should you set AUTH_USER_MODEL before your first migration?

**Follow-up**: What makes changing a deployed project's user model expensive?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Django, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M05). Address the follow-up explicitly: What makes changing a deployed project's user model expensive?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M05 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-django-22

- **Difficulty**: Core | **Milestone**: `M05`

**Question**: In the context of a Python full-stack booking service (Django), explain how you handle this core concept: How do Django migrations work, and how do you handle a conflict?

**Follow-up**: What makes a data migration safe to rerun after a partial failure?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Django, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M05). Address the follow-up explicitly: What makes a data migration safe to rerun after a partial failure?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M05 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-django-23

- **Difficulty**: Advanced | **Milestone**: `M05`

**Question**: In the context of a Python full-stack booking service (Django), explain how you handle this core concept: Add a non-null column to a table with 10 million rows.?

**Follow-up**: How would you keep old writers working during a staged backfill?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Django, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M05). Address the follow-up explicitly: How would you keep old writers working during a staged backfill?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M05 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-django-24

- **Difficulty**: Core | **Milestone**: `M05`

**Question**: In the context of a Python full-stack booking service (Django), explain how you handle this core concept: What does {% csrf_token %} actually prevent?

**Follow-up**: What check protects a state-changing request submitted by a session-authenticated browser?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Django, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M05). Address the follow-up explicitly: What check protects a state-changing request submitted by a session-authenticated browser?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M05 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-django-25

- **Difficulty**: Advanced | **Milestone**: `M05`

**Question**: In the context of a Python full-stack booking service (Django), explain how you handle this core concept: When are signals the wrong choice?

**Follow-up**: How can you prevent a notification from escaping a rolled-back transaction?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Django, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M05). Address the follow-up explicitly: How can you prevent a notification from escaping a rolled-back transaction?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M05 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-django-26

- **Difficulty**: Core | **Milestone**: `M05`

**Question**: In the context of a Python full-stack booking service (Django), explain how you handle this core concept: How do you cache in Django, and what could go stale?

**Follow-up**: Which cache keys must change when a reservation is cancelled?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Django, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M05). Address the follow-up explicitly: Which cache keys must change when a reservation is cancelled?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M05 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-django-27

- **Difficulty**: Advanced | **Milestone**: `M05`

**Question**: In the context of a Python full-stack booking service (Django), explain how you handle this core concept: How would you structure a large Django project?

**Follow-up**: Which application owns booking policy and which module translates HTTP errors?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Django, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M05). Address the follow-up explicitly: Which application owns booking policy and which module translates HTTP errors?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M05 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

## interview-django-28

- **Difficulty**: Core | **Milestone**: `M05`

**Question**: In the context of a Python full-stack booking service (Django), explain how you handle this core concept: How do you test a view that requires login?

**Follow-up**: How do you distinguish a redirect to login from a permission denial in a test?

<details>
<summary>Show answer, common mistake, exercise & scoring</summary>

**Spoken answer (30–60s)**: Anchor your answer in observable behavior: state the concrete invariant or trade-off for Django, show how the booking service enforces or measures it, and name one failure mode you guard against.

**Deeper reasoning**: Strong answers connect theory directly to production evidence in the booking codebase (Milestone M05). Address the follow-up explicitly: How do you distinguish a redirect to login from a permission denial in a test?

**Common wrong answer**: Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure.

**Practical exercise**: Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone M05 proving the edge case.

**Scoring guide**: 0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation.

</details>

