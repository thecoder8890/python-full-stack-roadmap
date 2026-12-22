<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# M10: Security and quality (Phase 4)

- **Source timeline**: Weeks 30-33 (public weeks: W31, W32, W33)
- **Objective**: Audit trust boundaries, sessions, CSRF, authorization negative tests, and redacted production settings.
- **Prerequisites**: M09
- **Estimated effort**: 6–10 hours/week (setup time separate from practice)

## Why This Milestone Matters

Every exercise in M10 connects back to the shared room-booking domain so you can verify your work with real commands and tests without needing to watch video first.

## Weekly Assignments

### W31

**Assignment**: Review data boundaries, sessions, CSRF and input handling

- **Evidence to save**: A data-flow diagram with a named safeguard per boundary
- **Stable tracker ID**: `w31-review-data-boundaries-sessi`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W32

**Assignment**: Test authorization and unhappy paths

- **Evidence to save**: Focused negative tests and a rationale for omitted cases
- **Stable tracker ID**: `w32-test-authorization-and-unhap`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W33

**Assignment**: Audit environment configuration and deployment settings

- **Evidence to save**: Redacted checklist with fixes and remaining risks
- **Stable tracker ID**: `w33-audit-environment-configurat`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

## Linked Skills

- `skill-security-owasp-top-10` (core): OWASP Top 10 — Map three relevant web risks to defensive tests in this application.
- `skill-security-sql-injection-and-parameterised-queries` (foundation): SQL injection and parameterised queries — Use a bound parameter for a room search containing an apostrophe.
- `skill-security-xss-csrf-and-django-s-protections` (core): XSS, CSRF and Django's protections — Verify escaped user content and CSRF enforcement on a session-backed form.
- `skill-security-password-hashing-and-auth-flows` (foundation): Password hashing and auth flows — Use framework password APIs and verify stored values never appear in responses.
- `skill-security-secrets-and-environment-configuration` (foundation): Secrets and environment configuration — Start with missing configuration and verify a useful redacted failure.
- `skill-security-rate-limiting-and-abuse-prevention` (core): Rate limiting and abuse prevention — Set an application quota and test its reset with a controlled clock.
- `skill-security-security-headers-https-and-django-checklist` (core): Security headers, HTTPS and Django checklist — Review secure settings under a production-style configuration without deploying.

## Linked Projects

- [Security hardening pass](../../projects/security-hardening-pass/README.md) (`brief`)

## Linked Interview Practice

- [Security — `interview-security-57`](../../interviews/security.md#interview-security-57)
- [Security — `interview-security-58`](../../interviews/security.md#interview-security-58)
- [Security — `interview-security-59`](../../interviews/security.md#interview-security-59)
- [Security — `interview-security-60`](../../interviews/security.md#interview-security-60)
- [Security — `interview-security-61`](../../interviews/security.md#interview-security-61)

## Completion Criterion

Mark `M10` complete only when every weekly evidence artifact above is saved and reproducible from a clean terminal session.

Navigation: [Previous: M09 Background work and real-time](../09-background-work-and-real-time/README.md) | [Full Roadmap](../../ROADMAP.md) | [Next: M11 Deployment and operations](../11-deployment-and-operations/README.md)
