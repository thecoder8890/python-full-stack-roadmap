<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# M08: Frontend enough to ship (Phase 3)

- **Source timeline**: Weeks 23-26 (public weeks: W24, W25, W26)
- **Objective**: Build an accessible HTML/CSS/JS booking UI that switches between DRF and FastAPI and handles race-safe loading, conflicts, and errors.
- **Prerequisites**: M06, M07
- **Estimated effort**: 6–10 hours/week (setup time separate from practice)

## Why This Milestone Matters

Every exercise in M08 connects back to the shared room-booking domain so you can verify your work with real commands and tests without needing to watch video first.

## Weekly Assignments

### W24

**Assignment**: Build a semantic form and keyboard-accessible slot list

- **Evidence to save**: A complete keyboard-only reservation flow
- **Stable tracker ID**: `w24-build-a-semantic-form-and-ke`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W25

**Assignment**: Handle asynchronous loading, errors and backend changes

- **Evidence to save**: A delayed response cannot overwrite the new backend's data
- **Stable tracker ID**: `w25-handle-asynchronous-loading`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W26

**Assignment**: Finish the responsive UI and compare optional React or HTMX approaches

- **Evidence to save**: Mobile and desktop checks covering empty and conflict states
- **Stable tracker ID**: `w26-finish-the-responsive-ui-and`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

## Linked Skills

- `skill-frontend-html-and-css-fundamentals` (foundation): HTML and CSS fundamentals — Build an accessible form with readable labels and a narrow-screen layout.
- `skill-frontend-javascript-essentials-dom-fetch-async` (foundation): JavaScript essentials (DOM, fetch, async) — Handle a non-success fetch response and restore interactive controls.
- `skill-frontend-htmx-or-alpine-js` (core): HTMX or Alpine.js — Update a slot list with a partial response while preserving focus.
- `skill-frontend-tailwind-or-bootstrap` (core): Tailwind or Bootstrap — Recreate one form with a CSS utility or component library and inspect keyboard behavior.
- `skill-frontend-react-basics-and-consuming-a-python-api` (core): React basics and consuming a Python API — Build an optional React slot component with loading, error and empty states.
- `skill-frontend-template-versus-spa-trade-offs` (core): Template versus SPA trade-offs — Compare the number of network steps for server rendering and an SPA.

## Linked Projects

- [Django app with a React frontend](../../projects/booking-web-ui/README.md) (`tested-implementation`)
- [Blog with HTMX interactivity](../../projects/htmx-interactive-blog/README.md) (`brief`)

## Completion Criterion

Mark `M08` complete only when every weekly evidence artifact above is saved and reproducible from a clean terminal session.

Navigation: [Previous: M07 FastAPI and async](../07-fastapi-and-async/README.md) | [Full Roadmap](../../ROADMAP.md) | [Next: M09 Background work and real-time](../09-background-work-and-real-time/README.md)
