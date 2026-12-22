# Security Policy

## Scope

This repository (`python-full-stack-roadmap`) contains educational materials,
runnable learning examples, local developer scripts, and sample demo apps.

- **In scope**:
  - Vulnerabilities in repository scripts, generators, validators, or sample
    applications that affect users running them locally.
  - Accidental exposure of real secrets, tokens, or private files.
  - Dependency vulnerabilities in pinned development/runtime configurations.
- **Educational / demo caveats**:
  - Local demo apps intentionally include simplified, **local-only demo
    credentials** (`alice` / `bob` with `demo-password`) and `POST /_test/reset`
    for teaching purposes.
  - **Never enable demo authentication, sample secrets, debug servers, or
    relaxed CORS/CSRF settings in production deployments.** Both backends refuse
    demo auth and test resets when `APP_ENV=production`.

## Reporting a Vulnerability

Please **do not** open a public issue, pull request, or discussion for suspected
security vulnerabilities. Report them privately to the repository maintainer
(`thecoder8890`) via GitHub's private Security Advisory channel with affected
paths, minimal reproduction steps, and impact assessment.
