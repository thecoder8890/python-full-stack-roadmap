<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# M11: Deployment and operations (Phase 5)

- **Source timeline**: Weeks 33-37 (public weeks: W34, W35, W36, W37)
- **Objective**: Containerize both stacks behind a reverse proxy with readiness probes, rollback rehearsals, and structured request-ID logs.
- **Prerequisites**: M10
- **Estimated effort**: 8–12 hours/week (setup time separate from practice)

## Why This Milestone Matters

Every exercise in M11 connects back to the shared room-booking domain so you can verify your work with real commands and tests without needing to watch video first.

## Weekly Assignments

### W34

**Assignment**: Containerize application processes and configure readiness

- **Evidence to save**: Local startup from an empty project-specific volume
- **Stable tracker ID**: `w34-containerize-application-pro`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W35

**Assignment**: Add a reverse proxy and static file strategy

- **Evidence to save**: Successful asset loads and service routing
- **Stable tracker ID**: `w35-add-a-reverse-proxy-and-stat`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W36

**Assignment**: Prepare a deployment workflow and a rollback rehearsal

- **Evidence to save**: A local dry run and documented approval steps
- **Stable tracker ID**: `w36-prepare-a-deployment-workflo`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W37

**Assignment**: Instrument health, errors and latency

- **Evidence to save**: A controlled local failure produces a useful sanitized log
- **Stable tracker ID**: `w37-instrument-health-errors-and`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

## Linked Skills

- `skill-deployment-gunicorn-uvicorn-and-process-models` (core): Gunicorn, uvicorn and process models — Estimate total concurrency from the selected server and worker configuration.
- `skill-deployment-nginx-as-a-reverse-proxy` (core): Nginx as a reverse proxy — Route two local backends under distinct prefixes and verify forwarded paths.
- `skill-deployment-static-and-media-file-handling` (core): Static and media file handling — Explain why packaged assets and user uploads need different handling.
- `skill-deployment-docker-and-docker-compose` (core): Docker and docker-compose — Start both isolated stacks and demonstrate readiness without arbitrary sleeps.
- `skill-deployment-environment-config-and-twelve-factor` (core): Environment config and twelve-factor — Switch configuration through environment variables without changing application code.
- `skill-deployment-ci-cd-pipelines` (core): CI/CD pipelines — Run the local equivalent of CI and explain how a failure blocks release.
- `skill-deployment-hosting-railway-render-fly-io-vps-aws` (core): Hosting (Railway, Render, Fly.io, VPS, AWS) — Compare two hosting options with date-stamped limits or leave costs unknown.
- `skill-deployment-zero-downtime-deploys-and-migrations` (advanced): Zero-downtime deploys and migrations — Demonstrate old and new application versions reading an expanded schema.

## Linked Projects

- [Containerised stack with docker-compose](../../projects/docker-compose-booking-stack/README.md) (`brief`)
- [CI/CD pipeline with tests and deploy](../../projects/ci-cd-quality-pipeline/README.md) (`brief`)

## Linked Interview Practice

- [Deployment — `interview-deployment-63`](../../interviews/deployment.md#interview-deployment-63)
- [Deployment — `interview-deployment-64`](../../interviews/deployment.md#interview-deployment-64)
- [Deployment — `interview-deployment-65`](../../interviews/deployment.md#interview-deployment-65)
- [Deployment — `interview-deployment-66`](../../interviews/deployment.md#interview-deployment-66)
- [Deployment — `interview-deployment-67`](../../interviews/deployment.md#interview-deployment-67)

## Completion Criterion

Mark `M11` complete only when every weekly evidence artifact above is saved and reproducible from a clean terminal session.

Navigation: [Previous: M10 Security and quality](../10-security-and-quality/README.md) | [Full Roadmap](../../ROADMAP.md) | [Next: M12 Performance](../12-performance/README.md)
