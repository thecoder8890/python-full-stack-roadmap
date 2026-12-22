<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# M02: The web and your tools (Phase 0)

- **Source timeline**: Weeks 4-6 (public weeks: W05, W06)
- **Objective**: Trace DNS, HTTP methods, status codes, JSON payloads, and Git branches/diffs without guessing.
- **Prerequisites**: M01
- **Estimated effort**: 5–8 hours/week (setup time separate from practice)

## Why This Milestone Matters

Every exercise in M02 connects back to the shared room-booking domain so you can verify your work with real commands and tests without needing to watch video first.

## Weekly Assignments

### W05

**Assignment**: Trace DNS, HTTP and JSON using a local endpoint and a diagram

- **Evidence to save**: Annotated request, response and explanation of where DNS is bypassed on localhost
- **Stable tracker ID**: `w05-trace-dns-http-and-json-usin`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W06

**Assignment**: Practice branches, diffs, reviews and documentation

- **Evidence to save**: A clean local change series with meaningful history, no artificial commit quota
- **Stable tracker ID**: `w06-practice-branches-diffs-revi`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

## Linked Skills

- `skill-web-fundamentals-how-the-web-works-dns-http-request-life` (foundation): How the web works (DNS, HTTP, request lifecycle) — Trace a browser request through name resolution, connection and application response.
- `skill-web-fundamentals-http-methods-status-codes-headers` (foundation): HTTP methods, status codes, headers — Compare GET, POST and DELETE behavior including a repeated cancellation.
- `skill-web-fundamentals-wsgi-and-asgi` (core): WSGI and ASGI — Explain which deployment interface supports a long-lived connection in the selected stack.
- `skill-web-fundamentals-cors-and-same-origin-policy` (core): CORS and same-origin policy — Show how a browser origin differs by port and why a command-line client behaves differently.
- `skill-web-fundamentals-cookies-sessions-and-tokens` (core): Cookies, sessions and tokens — Trace login, authenticated access and logout without logging credentials.
- `skill-web-fundamentals-templating-and-server-side-rendering` (core): Templating and server-side rendering — Render a slot list and verify escaping of a room name containing punctuation.

## Linked Projects

- [Weather or news dashboard from a public API](../../projects/resilient-weather-dashboard/README.md) (`brief`)

## Linked Interview Practice

- [Web — `interview-web-47`](../../interviews/web.md#interview-web-47)
- [Web — `interview-web-48`](../../interviews/web.md#interview-web-48)
- [Web — `interview-web-49`](../../interviews/web.md#interview-web-49)
- [Web — `interview-web-50`](../../interviews/web.md#interview-web-50)
- [Web — `interview-web-51`](../../interviews/web.md#interview-web-51)

## Completion Criterion

Mark `M02` complete only when every weekly evidence artifact above is saved and reproducible from a clean terminal session.

Navigation: [Previous: M01 Python properly](../01-python-properly/README.md) | [Full Roadmap](../../ROADMAP.md) | [Next: M03 Python at a professional level](../03-python-at-a-professional-level/README.md)
