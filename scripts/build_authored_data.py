#!/usr/bin/env python3
"""Build the original authored public JSON datasets for roadmap, skills, projects, and interviews.

Reads `private/raw_extracts.json` ONLY to preserve exact stable IDs, levels,
categories, and source row mappings. All teaching content, observable "I can"
statements, Given/When/Then scenarios, and interview Q&As are original.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
PRIVATE_EXTRACTS = REPO_ROOT / "private" / "raw_extracts.json"
DATA_DIR = REPO_ROOT / "data"
SCHEMA_VERSION = 1


def slugify(value: str, max_len: int = 48) -> str:
    text = re.sub(r"[^a-z0-9]+", "-", value.lower().strip())
    return re.sub(r"-{2,}", "-", text).strip("-")[:max_len].rstrip("-")


# --- Section 17: 14 Milestones & 52 Weekly Assignments ---
MILESTONES_SPEC = [
    ("M01", "01-python-properly", "Phase 0", "Weeks 1-4", "Python properly",
     "Write clean standard-library Python scripts with strict input validation, predictable exit codes, and zero external dependencies.",
     ["None — works before installing pip, Docker, or a database."], "6–10 hours/week (practice), +1 hour one-time Python install",
     ["W01", "W02", "W03", "W04"], ["project-cli-tool-packaged-and-published"]),
    ("M02", "02-the-web-and-your-tools", "Phase 0", "Weeks 4-6", "The web and your tools",
     "Trace DNS, HTTP methods, status codes, JSON payloads, and Git branches/diffs without guessing.",
     ["M01"], "5–8 hours/week", ["W05", "W06"], ["project-weather-or-news-dashboard-from-a-public-api"]),
    ("M03", "03-python-at-a-professional-level", "Phase 1", "Weeks 6-9", "Python at a professional level",
     "Package a typed CLI with pyproject.toml, pytest fixtures, generators, context managers, and local CI checks.",
     ["M01", "M02"], "6–10 hours/week", ["W07", "W08", "W09"], ["project-cli-tool-packaged-and-published"]),
    ("M04", "04-databases-and-sql", "Phase 1", "Weeks 9-12", "Databases and SQL",
     "Model rooms, slots, users, and bookings relationally; enforce invariants in PostgreSQL and read EXPLAIN plans.",
     ["M03"], "6–10 hours/week", ["W10", "W11", "W12"], ["project-booking-system-with-availability-logic"]),
    ("M05", "05-django-core", "Phase 2", "Weeks 12-17", "Django core",
     "Build a server-rendered, authenticated Django booking workflow with migrations, forms, admin, and ownership checks.",
     ["M04"], "8–12 hours/week", ["W13", "W14", "W15", "W16", "W17"], ["project-personal-portfolio-with-a-django-blog", "project-to-do-app-with-user-accounts"]),
    ("M06", "06-django-rest-framework", "Phase 2", "Weeks 17-20", "Django REST Framework",
     "Expose the shared booking API contract in DRF with normalized error shapes, object permissions, OpenAPI docs, and contract tests.",
     ["M05"], "8–12 hours/week", ["W18", "W19", "W20"], ["project-rest-api-with-drf-full-crud-and-relationships"]),
    ("M07", "07-fastapi-and-async", "Phase 3", "Weeks 20-23", "FastAPI and async",
     "Rebuild the identical booking contract in FastAPI with Pydantic validation, dependency injection, and transaction isolation, then compare trade-offs.",
     ["M06"], "8–12 hours/week", ["W21", "W22", "W23"], ["project-same-api-rebuilt-in-fastapi"]),
    ("M08", "08-frontend-enough-to-ship", "Phase 3", "Weeks 23-26", "Frontend enough to ship",
     "Build an accessible HTML/CSS/JS booking UI that switches between DRF and FastAPI and handles race-safe loading, conflicts, and errors.",
     ["M06", "M07"], "6–10 hours/week", ["W24", "W25", "W26"], ["project-django-app-with-a-react-frontend", "project-blog-with-htmx-interactivity"]),
    ("M09", "09-background-work-and-real-time", "Phase 4", "Weeks 26-30", "Background work and real-time",
     "Offload post-commit booking notifications to idempotent workers, add scheduled reports, and converge live updates across tabs.",
     ["M07", "M08"], "8–12 hours/week", ["W27", "W28", "W29", "W30"], ["project-background-job-pipeline-with-celery", "project-real-time-chat-or-notifications"]),
    ("M10", "10-security-and-quality", "Phase 4", "Weeks 30-33", "Security and quality",
     "Audit trust boundaries, sessions, CSRF, authorization negative tests, and redacted production settings.",
     ["M09"], "6–10 hours/week", ["W31", "W32", "W33"], ["project-security-hardening-pass"]),
    ("M11", "11-deployment-and-operations", "Phase 5", "Weeks 33-37", "Deployment and operations",
     "Containerize both stacks behind a reverse proxy with readiness probes, rollback rehearsals, and structured request-ID logs.",
     ["M10"], "8–12 hours/week", ["W34", "W35", "W36", "W37"], ["project-containerised-stack-with-docker-compose", "project-ci-cd-pipeline-with-tests-and-deploy"]),
    ("M12", "12-performance", "Phase 5", "Weeks 37-41", "Performance",
     "Measure baseline latency, eliminate N+1 queries, evaluate one index and one cache policy, and explain benchmark variance honestly.",
     ["M11"], "6–10 hours/week", ["W38", "W39", "W40", "W41"], ["project-performance-optimisation-case-study"]),
    ("M13", "13-system-design-and-depth", "Phase 6", "Weeks 41-45", "System design and depth",
     "Estimate single-service capacity, design for 10x load, map dependency failures, and write an ADR with explicit cost assumptions.",
     ["M12"], "6–10 hours/week", ["W42", "W43", "W44", "W45"], ["project-multi-tenant-saas-starter", "project-zero-downtime-migration-on-a-large-table"]),
    ("M14", "14-portfolio-and-applying", "Phase 6", "Weeks 45-52", "Portfolio and applying",
     "Ship three verifiable portfolio artifacts, publish honest technical writing, practice timed interviews, and close remaining gaps.",
     ["M13"], "6–10 hours/week", ["W46", "W47", "W48", "W49", "W50", "W51", "W52"], ["project-open-source-contribution-to-a-python-project", "project-clone-of-a-product-you-actually-use"]),
]

WEEKS_SPEC = [
    ("W01", "M01", "Run the duplicate checker and trace the first four rows", "A passing clean run and an explanation of the duplicate exit code"),
    ("W02", "M01", "Build a file organizer with a dry run", "A temporary directory test showing collisions leave originals intact"),
    ("W03", "M01", "Create a local HTTP client for a fixture server", "Successful JSON parsing and a handled timeout"),
    ("W04", "M01", "Turn the checker into a CSV report generator", "Three repeatable CLI demos with sample files"),
    ("W05", "M02", "Trace DNS, HTTP and JSON using a local endpoint and a diagram", "Annotated request, response and explanation of where DNS is bypassed on localhost"),
    ("W06", "M02", "Practice branches, diffs, reviews and documentation", "A clean local change series with meaningful history, no artificial commit quota"),
    ("W07", "M03", "Package one CLI with a console entry point and type annotations", "Install and run from a new virtual environment"),
    ("W08", "M03", "Add fixtures, parametrization, generators and context managers", "Test output including an exception that still closes the file"),
    ("W09", "M03", "Add local lint, type and test commands with a CI workflow", "A reproducible local run and workflow validation"),
    ("W10", "M04", "Model rooms, slots, users and bookings", "Entity diagram with keys and invalid cases"),
    ("W11", "M04", "Write 30 SQL exercises with seed data", "Ten filters and joins, ten aggregates, five window queries and five transaction or constraint exercises"),
    ("W12", "M04", "Inspect plans before and after one index", "Two saved plans and a reason for retaining or dropping the index"),
    ("W13", "M05", "Create a Django project and configure development settings", "A passing application check and a rendered home page"),
    ("W14", "M05", "Implement models, migrations and seed commands", "A blank database populated twice with stable counts"),
    ("W15", "M05", "Create forms, views and server-rendered CRUD", "Happy path plus an invalid form that preserves entered values"),
    ("W16", "M05", "Add login, ownership checks and admin search", "Tests proving a second user cannot edit the first user's data"),
    ("W17", "M05", "Finish the server-rendered booking flow", "A walkthrough from sign-in to cancellation and a permission test"),
    ("W18", "M06", "Expose serializers and list endpoints in DRF", "Example responses matching the agreed schema"),
    ("W19", "M06", "Implement authenticated booking and cancellation", "Tests for success, conflict and denied access"),
    ("W20", "M06", "Write OpenAPI examples and reusable contract tests", "A client can complete the flow using the documented contract"),
    ("W21", "M07", "Build the equivalent FastAPI routes", "Matching success responses against its own seeded database"),
    ("W22", "M07", "Add request validation, dependency injection and transaction handling", "Failure responses match the shared error format"),
    ("W23", "M07", "Compare both backends on the same workload", "A reproducible script with honest results or an explicit unmeasured status"),
    ("W24", "M08", "Build a semantic form and keyboard-accessible slot list", "A complete keyboard-only reservation flow"),
    ("W25", "M08", "Handle asynchronous loading, errors and backend changes", "A delayed response cannot overwrite the new backend's data"),
    ("W26", "M08", "Finish the responsive UI and compare optional React or HTMX approaches", "Mobile and desktop checks covering empty and conflict states"),
    ("W27", "M09", "Move a confirmation task to a worker", "A committed booking triggers one local notification"),
    ("W28", "M09", "Make repeated jobs safe and add retry limits", "Replaying an event produces one observable result"),
    ("W29", "M09", "Create a scheduled occupancy report", "A fixed time window gives reproducible totals"),
    ("W30", "M09", "Add a live update or polling fallback", "Two tabs converge after a reservation and a reconnect"),
    ("W31", "M10", "Review data boundaries, sessions, CSRF and input handling", "A data-flow diagram with a named safeguard per boundary"),
    ("W32", "M10", "Test authorization and unhappy paths", "Focused negative tests and a rationale for omitted cases"),
    ("W33", "M10", "Audit environment configuration and deployment settings", "Redacted checklist with fixes and remaining risks"),
    ("W34", "M11", "Containerize application processes and configure readiness", "Local startup from an empty project-specific volume"),
    ("W35", "M11", "Add a reverse proxy and static file strategy", "Successful asset loads and service routing"),
    ("W36", "M11", "Prepare a deployment workflow and a rollback rehearsal", "A local dry run and documented approval steps"),
    ("W37", "M11", "Instrument health, errors and latency", "A controlled local failure produces a useful sanitized log"),
    ("W38", "M12", "Measure the slowest list endpoint", "Baseline dataset, command, environment and response distribution"),
    ("W39", "M12", "Remove an N+1 query", "Query counts at two different page sizes"),
    ("W40", "M12", "Evaluate one database index and one cache policy", "An invalidation test and read versus write cost comparison"),
    ("W41", "M12", "Rerun the benchmark and explain variance", "Before and after table including any regressions"),
    ("W42", "M13", "Draw the single-service architecture and estimate capacity", "Request rate assumptions, bottleneck and uncertainty"),
    ("W43", "M13", "Design for ten times the load", "A scaling decision tied to an observed or stated limit"),
    ("W44", "M13", "Compare failure handling and consistency choices", "A failure matrix covering database, worker and cache outages"),
    ("W45", "M13", "Write an architecture decision record and a cost model", "One chosen approach, two alternatives and explicit cost assumptions"),
    ("W46", "M14", "Select three portfolio artifacts and remove stale setup steps", "Clean setup checks for each artifact"),
    ("W47", "M14", "Draft a technical post on duplicate reservations", "Reproducible example and a test readers can run"),
    ("W48", "M14", "Draft a framework comparison article", "Side-by-side files and measured or qualified claims"),
    ("W49", "M14", "Prepare a small upstream contribution locally", "A focused diff and a draft PR description without submitting it"),
    ("W50", "M14", "Practice a coding interview and a system design interview", "Timed answers, rubric scores and two gaps"),
    ("W51", "M14", "Rehearse a 15-minute portfolio explanation", "A demo outline with fallback screenshots or a tested transcript"),
    ("W52", "M14", "Repeat the entry diagnostic and plan further practice", "Evidence links for three projects and an optional application tracker"),
]

# --- Section 18: 99 Skill Evidence Tasks keyed by Excel Row ---
SKILL_EVIDENCE_BY_ROW: dict[int, str] = {
    5: "Parse three valid bookings and reject an empty room without losing leading zeros.",
    6: "Separate parsing from printing and test positional and keyword calls.",
    7: "Stop a CSV generator after three matches and count lines consumed.",
    8: "Represent a slot as a value object and check equality and readable output.",
    9: "Wrap a service function with timing while preserving its name and return value.",
    10: "Show cleanup after a deliberate exception in a temporary file operation.",
    11: "Map a domain conflict to a specific exception without hiding unrelated errors.",
    12: "Catch a possible missing booking with a static type check and fix it.",
    13: "Group reservations using collections and produce a report using pathlib and csv.",
    14: "Rebuild the CLI environment from documented dependencies on a clean checkout.",
    15: "Run two simulated I/O waits concurrently and cancel one with cleanup.",
    16: "Choose between a process, thread and coroutine for three tasks and state interpreter assumptions.",
    17: "Parametrize valid, invalid and duplicate CSV inputs with isolated fixtures.",
    18: "Install the built wheel in an empty environment and invoke the console entry point.",
    19: "Trace a browser request through name resolution, connection and application response.",
    20: "Compare GET, POST and DELETE behavior including a repeated cancellation.",
    21: "Explain which deployment interface supports a long-lived connection in the selected stack.",
    22: "Show how a browser origin differs by port and why a command-line client behaves differently.",
    23: "Trace login, authenticated access and logout without logging credentials.",
    24: "Render a slot list and verify escaping of a room name containing punctuation.",
    25: "Split domain code from environment settings and explain startup imports.",
    26: "Create a room and query its related slots without hard-coded primary keys.",
    27: "Apply a migration on empty and populated databases and verify row counts.",
    28: "Count queries for related room and booking data at two page sizes.",
    29: "Implement one view two ways and justify which version is easier to maintain.",
    30: "Reject an invalid slot in a form and show field-level feedback.",
    31: "Add an admin filter and keep private user data out of the list display.",
    32: "Demonstrate owner access and another user's denial with two fixtures.",
    33: "Attach a request ID and trace its lifetime through success and error responses.",
    34: "Replace a hidden side effect with an explicit service call and test ordering.",
    35: "Invalidate a cached availability view after a successful booking.",
    36: "Serialize nested room details without allowing ownership changes.",
    37: "Prove list filtering and object checks independently.",
    38: "Use a reusable user fixture to test an authenticated view.",
    39: "Compare polling and an async status update using a disconnect scenario.",
    40: "Validate a path ID and a bounded query parameter in a FastAPI route.",
    41: "Reject a malformed request and normalize validation details.",
    42: "Override a dependency in a test and restore it after the test.",
    43: "Demonstrate why synchronous database work can delay other async requests.",
    44: "Compare the generated API schema against a documented success and error example.",
    45: "Prove startup resources close when the test application exits.",
    46: "Run the same API test under two dependency configurations.",
    47: "Create two isolated Flask applications with one shared blueprint.",
    48: "Render a Flask template with safe defaults for missing values.",
    49: "Configure a Flask extension through the application factory and test isolation.",
    50: "Show which operations require an app context and which require a request context.",
    51: "Normalize a repeated room description into a separate relation.",
    52: "Return rooms with zero active reservations using an outer join.",
    53: "Compare a typed column with JSONB for a frequently filtered field.",
    54: "Identify scan type and estimated row count in a saved PostgreSQL plan.",
    55: "Use two independent transactions to demonstrate the booking invariant.",
    56: "Express the same restricted read in SQLAlchemy Core and ORM syntax.",
    57: "Apply an Alembic migration and compare the resulting schema with the model.",
    58: "Calculate a connection budget across workers and verify sessions close.",
    59: "Document cache expiry and prove the database remains authoritative on a stale hit.",
    60: "Build an accessible form with readable labels and a narrow-screen layout.",
    61: "Handle a non-success fetch response and restore interactive controls.",
    62: "Update a slot list with a partial response while preserving focus.",
    63: "Recreate one form with a CSS utility or component library and inspect keyboard behavior.",
    64: "Build an optional React slot component with loading, error and empty states.",
    65: "Compare the number of network steps for server rendering and an SPA.",
    66: "Choose resource names and describe a compatible field addition.",
    67: "Sort tied timestamps deterministically and verify pages do not overlap on a fixed dataset.",
    68: "Return the same error shape for equivalent failures in both frameworks.",
    69: "Validate representative requests and responses against the published schema.",
    70: "Replay a synthetic webhook and confirm a single business effect.",
    71: "Trace a local task from enqueue through acknowledgment and result recording.",
    72: "Retry a transient task and show how a stable event ID prevents repeats.",
    73: "Run a report twice for one date and verify a single final result.",
    74: "Reconnect a notification client and fetch changes missed while offline.",
    75: "Map three relevant web risks to defensive tests in this application.",
    76: "Use a bound parameter for a room search containing an apostrophe.",
    77: "Verify escaped user content and CSRF enforcement on a session-backed form.",
    78: "Use framework password APIs and verify stored values never appear in responses.",
    79: "Start with missing configuration and verify a useful redacted failure.",
    80: "Set an application quota and test its reset with a controlled clock.",
    81: "Review secure settings under a production-style configuration without deploying.",
    82: "Estimate total concurrency from the selected server and worker configuration.",
    83: "Route two local backends under distinct prefixes and verify forwarded paths.",
    84: "Explain why packaged assets and user uploads need different handling.",
    85: "Start both isolated stacks and demonstrate readiness without arbitrary sleeps.",
    86: "Switch configuration through environment variables without changing application code.",
    87: "Run the local equivalent of CI and explain how a failure blocks release.",
    88: "Compare two hosting options with date-stamped limits or leave costs unknown.",
    89: "Demonstrate old and new application versions reading an expanded schema.",
    90: "Follow a request ID across components and inspect logs for private fields.",
    91: "Capture a synthetic application error with a local test sink.",
    92: "Locate the most expensive step in one measured request.",
    93: "Define an actionable alert with a time window and recovery condition.",
    94: "Move the booking invariant out of the view and test it at the service boundary.",
    95: "Draw request flow and identify the source of truth for availability.",
    96: "Explain what happens to session state when switching application replicas.",
    97: "Justify keeping or separating a worker using deployment and failure needs.",
    98: "Test the same business identifier in two tenants without cross-tenant results.",
    99: "Write a focused review comment with a failing test and proposed fix.",
    100: "Trace an unfamiliar endpoint from route to persistence and reproduce a bug.",
    101: "Have a fresh checkout follow the documented example without hidden setup.",
    102: "Compare dictionary lookup with a linear scan for duplicate detection.",
    103: "Split a feature into independently testable increments and state assumptions.",
}

# --- Section 19: 30 Project Acceptance Scenarios keyed by Excel Row ---
PROJECT_SCENARIOS_BY_ROW: dict[int, tuple[str, str, str, str]] = {
    # row: (slug, status, weekly_link, acceptance_scenario)
    5: ("django-portfolio-blog", "brief", "W15", "Given a database with one published post and one draft post, When an anonymous visitor loads the list, searches for the draft title, or visits the draft URL directly, Then only the published post is visible, drafts return 404, and an empty blog renders an accessible empty state."),
    6: ("cli-booking-checker", "tested-implementation", "W07", "Given a built wheel of the booking duplicate checker, When installed into a fresh virtual environment outside the source directory and executed against clean.csv and sample.csv, Then clean exits 0 and sample exits 1 with exact duplicate diagnostics."),
    7: ("multi-user-todo", "brief", "W16", "Given two authenticated users who each create a task with the identical title 'Review slots', When user A completes their task and requests user B's task ID, Then user B's task remains incomplete and cross-user lookup returns 404 without leaking details."),
    8: ("resilient-weather-dashboard", "brief", "W03", "Given a local fake API provider that returns valid readings first and then times out, When the dashboard refreshes during the outage, Then it displays the last successful reading with its age and an accessible retry control."),
    9: ("url-shortener-analytics", "brief", "W14", "Given a deterministic fixture that forces a short-code collision, When a new URL is submitted, Then the existing destination remains intact and a distinct code is generated within bounded retries."),
    10: ("drf-booking-api", "tested-implementation", "W19", "Given the Django REST Framework booking API with room CRUD and reservation endpoints, When a client attempts to delete a room that has an active reservation, Then the API refuses deletion without breaking referential integrity and passes C01-C14."),
    11: ("fastapi-booking-api", "tested-implementation", "W22", "Given the FastAPI booking API running against its own isolated database, When the exact DRF black-box contract suite C01-C14 runs unchanged against the FastAPI base URL, Then every assertion passes with matching status codes and error shapes."),
    12: ("jwt-auth-refresh-rotation", "brief", "W31", "Given a maintained JWT library and a controlled clock, When a refresh token expires, is rotated, or is revoked on logout, Then old refresh tokens are rejected and synthetic accounts cannot reuse revoked tokens."),
    13: ("htmx-interactive-blog", "brief", "W26", "Given a server-rendered blog enhanced with HTMX filtering, When a user filters articles with JS enabled it swaps only the list fragment and updates history, and When JavaScript is disabled standard links still render the filtered page."),
    14: ("stripe-test-store", "brief", "W28", "Given a local fake payment webhook event delivered twice with the same event ID, When the handler processes both deliveries, Then exactly one fulfillment record is created and orders display a pending state until confirmation."),
    15: ("celery-report-pipeline", "brief", "W28", "Given a simulated worker crash before task acknowledgment, When the broker redelivers the occupancy report job for the same date, Then exactly one report row exists for that period."),
    16: ("file-upload-processor", "brief", "W32", "Given an unsupported MIME type or oversized fixture, When uploaded to the ingestion endpoint, Then the API rejects it before enqueuing work; a valid file transitions through a visible processing state in isolated storage."),
    17: ("realtime-booking-notifications", "brief", "W30", "Given a notification client that disconnects while two booking events occur, When it reconnects with its last seen event ID, Then it recovers both missed events without duplicating already-rendered notifications."),
    18: ("booking-availability-system", "tested-implementation", "W19", "Given one free slot in PostgreSQL, When two authenticated users submit concurrent reservations, Then exactly one receives 201 and one receives 409 slot_taken; after cancellation, a third booking succeeds with a new ID."),
    19: ("booking-web-ui", "tested-implementation", "W25", "Given the browser UI switching between rooms or backends while a slow request is in flight, When the stale response arrives after the newer one, Then the UI discards the stale response, renders only the active selection, and supports retry."),
    20: ("internal-booking-admin", "brief", "W16", "Given an operator role and a manager role, When an operator views a booking they succeed, When they attempt a manager-only cancellation they receive 403, and authorized changes are audited without logging secrets."),
    21: ("rate-limit-cache-layer", "brief", "W40", "Given a cached availability response showing a free slot, When a booking is committed and another client reads stale cache, Then the database invariant still rejects the second write with 409, and quota reset is verified with a controlled clock."),
    22: ("multi-tenant-booking-saas", "brief", "W44", "Given two tenants that both create a room named 'A', When either tenant lists, inspects, exports, or runs background tasks, Then zero cross-tenant rows appear."),
    23: ("full-text-search-corpus", "brief", "W12", "Given a small original corpus of room notes and guides, When searched, Then title matches rank above body matches with deterministic tie ordering and zero-match queries show a helpful empty state."),
    24: ("async-fixture-ingestion", "brief", "W21", "Given a local paginated fixture server that fails transiently on page 2, When the async pipeline runs with bounded concurrency, Then it retries safely, resumes, and deduplicates records by stable ID."),
    25: ("zero-downtime-migration", "brief", "W36", "Given a populated bookings table undergoing an expand-backfill-contract migration, When the batch backfill is interrupted and resumed while old readers stay online, Then no rows are lost and the point of irreversible rollback is explicitly documented."),
    26: ("query-optimization-case-study", "tested-implementation", "W39", "Given the slot-and-room list endpoint with an intentional N+1 pattern versus an optimized join/prefetch version, When measured at two page sizes, Then response payloads stay identical while query counts drop from O(N) to O(1) with raw measurements recorded."),
    27: ("docker-compose-booking-stack", "brief", "W34", "Given docker-compose with isolated DRF, FastAPI, PostgreSQL, and Nginx services, When started twice, Then migrations and seeds remain idempotent, and stopping/starting preserves user bookings unless volumes are explicitly pruned."),
    28: ("ci-cd-quality-pipeline", "brief", "W36", "Given a repository CI workflow and an isolated fixture containing a failing test, When the pipeline runs, Then the check fails and blocks release preparation while external deployment remains disabled by default."),
    29: ("security-hardening-pass", "brief", "W33", "Given a synthetic production configuration with DEBUG enabled and permissive cookies/origins, When the hardening audit runs, Then insecure defaults are rejected at startup and verified by defensive tests without exposing credentials."),
    30: ("live-app-observability", "brief", "W37", "Given a controlled server error triggered on a booking endpoint, When traced from the client-visible request ID to structured logs, Then the error is diagnosable without leaking secrets and the simulated alert clears after recovery."),
    31: ("public-api-keys-quotas", "brief", "W31", "Given two isolated demo API keys with separate quotas, When one key is revoked, Then its requests fail with 401 while the second key continues working and neither key appears in URLs, examples, or logs."),
    32: ("flask-to-fastapi-migration", "brief", "W21", "Given a small original Flask booking endpoint with a behavior test suite, When migrated to FastAPI, Then the same tests pass and any deliberate status/validation differences are documented."),
    33: ("open-source-pr-practice", "brief", "W49", "Given a real small documentation or test gap in this repository, When a contributor prepares a minimal local diff with a regression test and PR description, Then all checks pass locally with external submission kept optional."),
    34: ("original-room-scheduler", "brief", "W51", "Given an original room-scheduling workflow with synthetic data and original branding, When navigated using keyboard-only controls on narrow and desktop viewports, Then every core booking state meets documented accessibility criteria."),
}

# --- Section 21: 76 Interview Follow-ups keyed by Excel Row ---
INTERVIEW_FOLLOWUPS_BY_ROW: dict[int, str] = {
    5: "Can a tuple contain a list that changes, and what happens if you use that tuple as a dictionary key?",
    6: "How would you capture elapsed time even when the wrapped function raises an exception?",
    7: "How do you preserve keyword-only arguments while forwarding a call?",
    8: "How does your answer change by interpreter build and by CPU-bound versus I/O-bound workload?",
    9: "What happens to other requests when an async route calls a blocking library?",
    10: "How would you demonstrate that consuming an iterator a second time gives different results?",
    11: "What should your context manager return when it must allow an exception to propagate?",
    12: "Which nested object is still shared after a shallow copy of a booking payload?",
    13: "Where should validation go if construction may return a cached object?",
    14: "How would a regression test expose state shared across two independent calls?",
    15: "How do you recover a reproducible environment when a transitive dependency changes?",
    16: "What baseline would distinguish slow SQL from Python CPU time?",
    17: "At what point can middleware short-circuit a request and which cleanup still runs?",
    18: "How would you assert a bounded query count as the number of rooms grows?",
    19: "Which loading strategy suits one room per slot and which suits many slots per room?",
    20: "When does a simple function make a permission check easier to review?",
    21: "What makes changing a deployed project's user model expensive?",
    22: "What makes a data migration safe to rerun after a partial failure?",
    23: "How would you keep old writers working during a staged backfill?",
    24: "What check protects a state-changing request submitted by a session-authenticated browser?",
    25: "How can you prevent a notification from escaping a rolled-back transaction?",
    26: "Which cache keys must change when a reservation is cancelled?",
    27: "Which application owns booking policy and which module translates HTTP errors?",
    28: "How do you distinguish a redirect to login from a permission denial in a test?",
    29: "How would you prevent an internal model field from appearing in a response after a migration?",
    30: "Why must a list endpoint filter its queryset even if detail checks are correct?",
    31: "What happens when several results share the same sort value?",
    32: "How would your choice differ between a same-origin browser and an external API client?",
    33: "What should persist when the third nested object fails validation?",
    34: "How do you ensure a dependency override cannot leak into the following test?",
    35: "How would you measure an event loop delay independently of slow SQL?",
    36: "Should the string representation of an integer count as a valid JSON integer here?",
    37: "What closes a database session after an exception during request handling?",
    38: "Which requirement would make you reconsider your first framework choice?",
    39: "Which constraint prevents an impossible reservation even if application checks are skipped?",
    40: "How should ties for third place affect the result and the selected window function?",
    41: "What evidence would show that inaccurate row estimates caused a poor plan?",
    42: "How would the losing transaction behave if the first writer rolled back?",
    43: "How would you bind parameters and confirm identical results for an ORM replacement?",
    44: "Which write overhead could make a seemingly useful index a poor trade?",
    45: "Which access pattern would justify changing your original database selection?",
    46: "How do you encode a stable cursor when timestamps repeat?",
    47: "Where might a cache satisfy the request without contacting the application?",
    48: "Why can a request succeed from a terminal and fail in a browser?",
    49: "When should a private resource look absent to an authenticated stranger?",
    50: "Which layer owns long-lived connections in your proposed deployment?",
    51: "What does your choice imply for logout and for credentials exposed to scripts?",
    52: "Which user interaction would justify the cost of a client-side application?",
    53: "What should happen if the database commits but the broker is unavailable?",
    54: "Where do you store a stable event identifier so replay remains safe after restart?",
    55: "Which failures should stop immediately and which should use bounded retries?",
    56: "How does a reconnecting client discover notifications it missed?",
    57: "Which boundary in the booking app deserves a defensive regression test first?",
    58: "How should an application adopt an updated framework password policy over time?",
    59: "How would you safely handle user-selected sort columns without interpolating raw input?",
    60: "How do you rotate a secret and prove it never appeared in logs?",
    61: "What configuration difference between development and production deserves a startup check?",
    62: "How do you avoid unfairly throttling unrelated users behind one shared network address?",
    63: "What should the service do if its database configuration is incomplete at startup?",
    64: "How do you keep an older page working while a new asset bundle rolls out?",
    65: "How does adding workers change your total database connection budget?",
    66: "Which schema change would break rollback to the previous release?",
    67: "Which test artifact should the release job consume to preserve build identity?",
    68: "How do you decide whether to roll back the code or roll forward a schema fix?",
    69: "How do collisions, expired links and click reporting affect your shortener design?",
    70: "What state prevents a second replica from serving an arbitrary request?",
    71: "Which operational cost would you accept to gain independent deployment?",
    72: "How could a missing tenant ID in a cache key undermine correct database filtering?",
    73: "Which signal would you check first before adding more application replicas?",
    74: "Which behavior deserves an integration test instead of a mocked unit test?",
    75: "How would you isolate an order-dependent failure and make it reproducible?",
    76: "What should a test double do for a timeout followed by a valid response?",
    77: "Which decision did you personally own and what evidence changed your mind?",
    78: "What is your first executable test when reading an unfamiliar repository?",
    79: "What dependency would widen your estimate and how can you reduce that uncertainty?",
    80: "Explain a booking conflict to a customer support colleague without database terms.",
}


def category_to_milestone(cat: str) -> str:
    low = cat.lower()
    if "python" in low:
        return "M01"
    if "web" in low or "http" in low:
        return "M02"
    if "django" in low and "rest" in low or "drf" in low:
        return "M06"
    if "django" in low:
        return "M05"
    if "fastapi" in low or "flask" in low:
        return "M07"
    if "database" in low or "sql" in low or "postgres" in low or "redis" in low:
        return "M04"
    if "frontend" in low or "html" in low or "react" in low:
        return "M08"
    if "api" in low:
        return "M06"
    if "async" in low or "background" in low or "job" in low or "celery" in low or "real-time" in low:
        return "M09"
    if "security" in low:
        return "M10"
    if "deploy" in low or "devops" in low or "ops" in low or "observability" in low:
        return "M11"
    if "perf" in low:
        return "M12"
    if "arch" in low or "system" in low or "design" in low:
        return "M13"
    if "test" in low:
        return "M03"
    return "M14"


def build_all() -> None:
    if not PRIVATE_EXTRACTS.is_file():
        raise SystemExit(f"Run scripts/import_workbook.py first; missing {PRIVATE_EXTRACTS}")

    raw = json.loads(PRIVATE_EXTRACTS.read_text(encoding="utf-8"))

    # 1. Roadmap JSON
    weeks_by_ms: dict[str, list[dict[str, Any]]] = {}
    weeks_all = []
    for wid, mid, assignment, evidence in WEEKS_SPEC:
        wobj = {
            "id": wid,
            "milestone_id": mid,
            "assignment": assignment,
            "evidence": evidence,
            "task_id": f"{wid.lower()}-{slugify(assignment, 28)}",
        }
        weeks_all.append(wobj)
        weeks_by_ms.setdefault(mid, []).append(wobj)

    milestones = []
    for mid, slug, phase, timeline, theme, objective, prereqs, effort, week_ids, proj_ids in MILESTONES_SPEC:
        milestones.append(
            {
                "id": mid,
                "slug": slug,
                "phase": phase,
                "source_timeline": timeline,
                "theme": theme,
                "objective": objective,
                "prerequisites": prereqs,
                "estimated_effort": effort,
                "week_ids": week_ids,
                "weeks": weeks_by_ms.get(mid, []),
                "project_ids": proj_ids,
            }
        )

    roadmap_payload = {
        "schema_version": SCHEMA_VERSION,
        "editorial_convention": "Shared boundary weeks in the source timeline (e.g., Weeks 1-4 and 4-6) represent transitions: close the earlier milestone and preview the next. The public checklist assigns 52 unique week numbers (W01-W52).",
        "phases_count": 7,
        "milestones": milestones,
        "weeks": weeks_all,
        "accelerated_12_week": [
            {"week": "Week 01", "maps_to": ["W01", "W07", "W08", "W09"], "focus": "Convert the duplicate checker into a typed, tested package."},
            {"week": "Week 02", "maps_to": ["W10", "W11", "W12"], "focus": "Model reservations and prove the partial unique constraint in SQL."},
            {"week": "Week 03", "maps_to": ["W13", "W14", "W15", "W16", "W17"], "focus": "Implement one authenticated Django booking workflow."},
            {"week": "Week 04", "maps_to": ["W18", "W19", "W20"], "focus": "Freeze the shared API contract and run DRF black-box tests."},
            {"week": "Week 05", "maps_to": ["W21", "W22", "W23"], "focus": "Port the workflow to FastAPI and document behavioral differences."},
            {"week": "Week 06", "maps_to": ["W24", "W25", "W26"], "focus": "Build the accessible browser UI covering loading, conflict, and recovery states."},
            {"week": "Week 07", "maps_to": ["W27", "W28", "W29", "W30"], "focus": "Prove replay safety for a background confirmation task."},
            {"week": "Week 08", "maps_to": ["W31", "W32", "W33"], "focus": "Review authorization boundaries and production-style settings."},
            {"week": "Week 09", "maps_to": ["W34", "W35", "W36", "W37"], "focus": "Run isolated containers and rehearse a local rollback."},
            {"week": "Week 10", "maps_to": ["W38", "W39", "W40", "W41"], "focus": "Measure baseline latency and eliminate an N+1 query."},
            {"week": "Week 11", "maps_to": ["W42", "W43", "W44", "W45"], "focus": "Defend one scaling decision and explicit cost model in an ADR."},
            {"week": "Week 12", "maps_to": ["W46", "W47", "W48", "W49", "W50", "W51", "W52"], "focus": "Polish one flagship project and run a timed mock interview."},
        ],
        "interview_sprint_14_day": [
            {"day": "Day 01", "topic": "Mutability, references and functions", "exercise": "Repair a shared mutable default argument and prove isolation with a regression test."},
            {"day": "Day 02", "topic": "Iterators, context managers and concurrency", "exercise": "Stream a large CSV fixture with a generator and verify cleanup on exception."},
            {"day": "Day 03", "topic": "Request lifecycle and middleware", "exercise": "Diagram one failing request showing where middleware short-circuits and what cleanup runs."},
            {"day": "Day 04", "topic": "ORM evaluation and joins", "exercise": "Eliminate repeated queries on slot listing and assert bounded query counts at two page sizes."},
            {"day": "Day 05", "topic": "Serializers and object permissions", "exercise": "Prove list queryset isolation independently of object-level permission checks."},
            {"day": "Day 06", "topic": "Async execution and dependencies", "exercise": "Override a blocking dependency in a FastAPI test and verify teardown restores defaults."},
            {"day": "Day 07", "topic": "Relational modeling", "exercise": "Explain the partial unique index for active reservations and how cancellation releases the slot."},
            {"day": "Day 08", "topic": "Indexes and pagination", "exercise": "Implement deterministic keyset pagination when multiple bookings share the same timestamp."},
            {"day": "Day 09", "topic": "Browser behavior", "exercise": "Trace an authenticated fetch request, CORS preflight, and 409 conflict UI recovery."},
            {"day": "Day 10", "topic": "Job delivery", "exercise": "Handle a duplicate confirmation event after worker failure using a stable event ID."},
            {"day": "Day 11", "topic": "Defensive configuration", "exercise": "Audit a synthetic production config for DEBUG, cookies, CORS, and redacted secret errors."},
            {"day": "Day 12", "topic": "Operations", "exercise": "Rehearse an expand-and-contract migration rollback without breaking older readers."},
            {"day": "Day 13", "topic": "System design", "exercise": "Defend a reservation surge architecture naming the source of truth and bottleneck."},
            {"day": "Day 14", "topic": "Mixed mock", "exercise": "Repeat your three weakest answers without notes and record concrete next exercises."},
        ],
    }

    # 2. Skills JSON (all 99 skills)
    skills_list = []
    for row in raw["skills"]:
        erow = row["excel_row"]
        skill_name = row["Skill"]
        cat = row["Category"]
        level = row["Level"].lower()
        evidence_task = SKILL_EVIDENCE_BY_ROW[erow]
        mid = category_to_milestone(cat)
        is_optional_branch = any(kw in f"{cat} {skill_name}".lower() for kw in ["flask", "react", "htmx", "alpine", "tailwind", "bootstrap"])
        skills_list.append(
            {
                "id": row["id"],
                "category": cat,
                "title": skill_name,
                "level": level,
                "optional_branch": is_optional_branch,
                "i_can": f"I can apply {skill_name} in the booking domain and verify the result with an executable check.",
                "evidence_task": evidence_task,
                "milestones": [mid],
                "projects": ["project-booking-system-with-availability-logic"] if mid in {"M04", "M06", "M07"} else ["project-cli-tool-packaged-and-published"],
            }
        )

    # 3. Projects JSON (all 30 projects)
    projects_list = []
    for row in raw["projects"]:
        erow = row["excel_row"]
        slug, status, week_ref, scenario = PROJECT_SCENARIOS_BY_ROW[erow]
        level = row["Level"].lower()
        mid = next((m["id"] for m in milestones if week_ref in m["week_ids"]), "M06")
        projects_list.append(
            {
                "id": row["id"],
                "slug": slug,
                "title": row["Project"],
                "level": level,
                "status": status,
                "week_ref": week_ref,
                "milestones": [mid],
                "stack": row.get("Stack", ""),
                "core_skills": [s.strip() for s in row.get("Core skills", "").split(",") if s.strip()],
                "skills": [s["id"] for s in skills_list if mid in s["milestones"]][:4],
                "acceptance_scenario": scenario,
                "honest_portfolio_bullet": f"Built {row['Project']} ({row.get('Stack', 'Python')}) verified by automated acceptance tests covering both happy-path and failure scenarios.",
            }
        )

    # 4. Interviews JSON (all 76 topics)
    interviews_list = []
    for row in raw["interviews"]:
        erow = row["excel_row"]
        cat = row["Category"]
        diff = row.get("Difficulty", "Core").lower()
        if diff not in {"beginner", "intermediate", "advanced", "foundation", "core"}:
            diff = "core"
        follow_up = INTERVIEW_FOLLOWUPS_BY_ROW[erow]
        mid = category_to_milestone(cat)

        # Special worked flagship question for Databases row 39 / concurrency
        if erow == 39:
            q_text = "A booking endpoint checks availability and then inserts a row. Two requests pass the check simultaneously. Explain the failure and the fix."
            spoken = "Both requests can read the same free slot before either transaction writes. Enforce one active booking per slot in the database, commit the winner, roll back the losing transaction, translate that specific constraint violation to HTTP 409, and refresh the UI."
            deeper = "Under ordinary Read Committed isolation, wrapping a SELECT check and INSERT in a transaction does not make concurrent reads mutually exclusive. A PostgreSQL partial unique index on (slot_id) WHERE cancelled_at IS NULL enforces the invariant atomically while keeping cancelled history. Separate slots with arbitrary overlapping time ranges require an exclusion constraint instead."
            mistake = "Disabling the Submit button in the browser limits one user's double-click, not two independent users or API clients."
            task = "Run `examples/booking/contract/test_contract.py` (test C06) using two independent connections and verify the rollback variant."
            scoring = "1 pt: explains the read-then-write race; 1 pt: names a durable DB constraint; 1 pt: handles rollback + 409; 1 pt: proposes a two-connection test."
        else:
            # Craft a fresh original primary question anchored to the concept & booking domain
            concept_hint = row.get("Question", "").rstrip("?").strip()
            q_text = f"In the context of a Python full-stack booking service ({cat}), explain how you handle this core concept: {concept_hint}?"
            spoken = f"Anchor your answer in observable behavior: state the concrete invariant or trade-off for {cat}, show how the booking service enforces or measures it, and name one failure mode you guard against."
            deeper = f"Strong answers connect theory directly to production evidence in the booking codebase (Milestone {mid}). Address the follow-up explicitly: {follow_up}"
            mistake = "Giving a textbook definition without explaining what breaks under concurrent traffic, invalid input, or partial failure."
            task = f"Answer the follow-up in 60 seconds without notes, then write a minimal failing test or trace in Milestone {mid} proving the edge case."
            scoring = "0: missing or incorrect; 1: names the concept; 2: applies it to the booking service with a failure case; 3: provides executable evidence and states a limitation."

        interviews_list.append(
            {
                "id": row["id"],
                "category": cat,
                "category_slug": slugify(cat),
                "difficulty": diff,
                "milestone_id": mid,
                "question": q_text,
                "follow_up": follow_up,
                "spoken_answer": spoken,
                "deeper_answer": deeper,
                "common_mistake": mistake,
                "practice_task": task,
                "scoring_guide": scoring,
            }
        )

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    (DATA_DIR / "roadmap.json").write_text(json.dumps(roadmap_payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (DATA_DIR / "skills.json").write_text(json.dumps({"schema_version": SCHEMA_VERSION, "items": skills_list}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (DATA_DIR / "projects.json").write_text(json.dumps({"schema_version": SCHEMA_VERSION, "items": projects_list}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (DATA_DIR / "interviews.json").write_text(json.dumps({"schema_version": SCHEMA_VERSION, "items": interviews_list}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(
        f"AUTHORED DATA OK: milestones={len(milestones)} weeks={len(weeks_all)} "
        f"skills={len(skills_list)} projects={len(projects_list)} interviews={len(interviews_list)}"
    )


if __name__ == "__main__":
    build_all()
