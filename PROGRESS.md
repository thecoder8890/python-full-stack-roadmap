<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Personal Progress Tracker (52 Unique Weeks)

Copy this checklist or use the browser-local tracker in [`docs/index.html`](docs/index.html) (supports JSON export/import by stable task ID).

| Done | Week | Milestone | Assignment | Evidence to Save | Stable ID |
| :---: | --- | --- | --- | --- | --- |
| [ ] | [W01](roadmap/01-python-properly/README.md#w01) | M01 | Run the duplicate checker and trace the first four rows | A passing clean run and an explanation of the duplicate exit code | `w01-run-the-duplicate-checker-an` |
| [ ] | [W02](roadmap/01-python-properly/README.md#w02) | M01 | Build a file organizer with a dry run | A temporary directory test showing collisions leave originals intact | `w02-build-a-file-organizer-with` |
| [ ] | [W03](roadmap/01-python-properly/README.md#w03) | M01 | Create a local HTTP client for a fixture server | Successful JSON parsing and a handled timeout | `w03-create-a-local-http-client-f` |
| [ ] | [W04](roadmap/01-python-properly/README.md#w04) | M01 | Turn the checker into a CSV report generator | Three repeatable CLI demos with sample files | `w04-turn-the-checker-into-a-csv` |
| [ ] | [W05](roadmap/02-the-web-and-your-tools/README.md#w05) | M02 | Trace DNS, HTTP and JSON using a local endpoint and a diagram | Annotated request, response and explanation of where DNS is bypassed on localhost | `w05-trace-dns-http-and-json-usin` |
| [ ] | [W06](roadmap/02-the-web-and-your-tools/README.md#w06) | M02 | Practice branches, diffs, reviews and documentation | A clean local change series with meaningful history, no artificial commit quota | `w06-practice-branches-diffs-revi` |
| [ ] | [W07](roadmap/03-python-at-a-professional-level/README.md#w07) | M03 | Package one CLI with a console entry point and type annotations | Install and run from a new virtual environment | `w07-package-one-cli-with-a-conso` |
| [ ] | [W08](roadmap/03-python-at-a-professional-level/README.md#w08) | M03 | Add fixtures, parametrization, generators and context managers | Test output including an exception that still closes the file | `w08-add-fixtures-parametrization` |
| [ ] | [W09](roadmap/03-python-at-a-professional-level/README.md#w09) | M03 | Add local lint, type and test commands with a CI workflow | A reproducible local run and workflow validation | `w09-add-local-lint-type-and-test` |
| [ ] | [W10](roadmap/04-databases-and-sql/README.md#w10) | M04 | Model rooms, slots, users and bookings | Entity diagram with keys and invalid cases | `w10-model-rooms-slots-users-and` |
| [ ] | [W11](roadmap/04-databases-and-sql/README.md#w11) | M04 | Write 30 SQL exercises with seed data | Ten filters and joins, ten aggregates, five window queries and five transaction or constraint exercises | `w11-write-30-sql-exercises-with` |
| [ ] | [W12](roadmap/04-databases-and-sql/README.md#w12) | M04 | Inspect plans before and after one index | Two saved plans and a reason for retaining or dropping the index | `w12-inspect-plans-before-and-aft` |
| [ ] | [W13](roadmap/05-django-core/README.md#w13) | M05 | Create a Django project and configure development settings | A passing application check and a rendered home page | `w13-create-a-django-project-and` |
| [ ] | [W14](roadmap/05-django-core/README.md#w14) | M05 | Implement models, migrations and seed commands | A blank database populated twice with stable counts | `w14-implement-models-migrations` |
| [ ] | [W15](roadmap/05-django-core/README.md#w15) | M05 | Create forms, views and server-rendered CRUD | Happy path plus an invalid form that preserves entered values | `w15-create-forms-views-and-serve` |
| [ ] | [W16](roadmap/05-django-core/README.md#w16) | M05 | Add login, ownership checks and admin search | Tests proving a second user cannot edit the first user's data | `w16-add-login-ownership-checks-a` |
| [ ] | [W17](roadmap/05-django-core/README.md#w17) | M05 | Finish the server-rendered booking flow | A walkthrough from sign-in to cancellation and a permission test | `w17-finish-the-server-rendered-b` |
| [ ] | [W18](roadmap/06-django-rest-framework/README.md#w18) | M06 | Expose serializers and list endpoints in DRF | Example responses matching the agreed schema | `w18-expose-serializers-and-list` |
| [ ] | [W19](roadmap/06-django-rest-framework/README.md#w19) | M06 | Implement authenticated booking and cancellation | Tests for success, conflict and denied access | `w19-implement-authenticated-book` |
| [ ] | [W20](roadmap/06-django-rest-framework/README.md#w20) | M06 | Write OpenAPI examples and reusable contract tests | A client can complete the flow using the documented contract | `w20-write-openapi-examples-and-r` |
| [ ] | [W21](roadmap/07-fastapi-and-async/README.md#w21) | M07 | Build the equivalent FastAPI routes | Matching success responses against its own seeded database | `w21-build-the-equivalent-fastapi` |
| [ ] | [W22](roadmap/07-fastapi-and-async/README.md#w22) | M07 | Add request validation, dependency injection and transaction handling | Failure responses match the shared error format | `w22-add-request-validation-depen` |
| [ ] | [W23](roadmap/07-fastapi-and-async/README.md#w23) | M07 | Compare both backends on the same workload | A reproducible script with honest results or an explicit unmeasured status | `w23-compare-both-backends-on-the` |
| [ ] | [W24](roadmap/08-frontend-enough-to-ship/README.md#w24) | M08 | Build a semantic form and keyboard-accessible slot list | A complete keyboard-only reservation flow | `w24-build-a-semantic-form-and-ke` |
| [ ] | [W25](roadmap/08-frontend-enough-to-ship/README.md#w25) | M08 | Handle asynchronous loading, errors and backend changes | A delayed response cannot overwrite the new backend's data | `w25-handle-asynchronous-loading` |
| [ ] | [W26](roadmap/08-frontend-enough-to-ship/README.md#w26) | M08 | Finish the responsive UI and compare optional React or HTMX approaches | Mobile and desktop checks covering empty and conflict states | `w26-finish-the-responsive-ui-and` |
| [ ] | [W27](roadmap/09-background-work-and-real-time/README.md#w27) | M09 | Move a confirmation task to a worker | A committed booking triggers one local notification | `w27-move-a-confirmation-task-to` |
| [ ] | [W28](roadmap/09-background-work-and-real-time/README.md#w28) | M09 | Make repeated jobs safe and add retry limits | Replaying an event produces one observable result | `w28-make-repeated-jobs-safe-and` |
| [ ] | [W29](roadmap/09-background-work-and-real-time/README.md#w29) | M09 | Create a scheduled occupancy report | A fixed time window gives reproducible totals | `w29-create-a-scheduled-occupancy` |
| [ ] | [W30](roadmap/09-background-work-and-real-time/README.md#w30) | M09 | Add a live update or polling fallback | Two tabs converge after a reservation and a reconnect | `w30-add-a-live-update-or-polling` |
| [ ] | [W31](roadmap/10-security-and-quality/README.md#w31) | M10 | Review data boundaries, sessions, CSRF and input handling | A data-flow diagram with a named safeguard per boundary | `w31-review-data-boundaries-sessi` |
| [ ] | [W32](roadmap/10-security-and-quality/README.md#w32) | M10 | Test authorization and unhappy paths | Focused negative tests and a rationale for omitted cases | `w32-test-authorization-and-unhap` |
| [ ] | [W33](roadmap/10-security-and-quality/README.md#w33) | M10 | Audit environment configuration and deployment settings | Redacted checklist with fixes and remaining risks | `w33-audit-environment-configurat` |
| [ ] | [W34](roadmap/11-deployment-and-operations/README.md#w34) | M11 | Containerize application processes and configure readiness | Local startup from an empty project-specific volume | `w34-containerize-application-pro` |
| [ ] | [W35](roadmap/11-deployment-and-operations/README.md#w35) | M11 | Add a reverse proxy and static file strategy | Successful asset loads and service routing | `w35-add-a-reverse-proxy-and-stat` |
| [ ] | [W36](roadmap/11-deployment-and-operations/README.md#w36) | M11 | Prepare a deployment workflow and a rollback rehearsal | A local dry run and documented approval steps | `w36-prepare-a-deployment-workflo` |
| [ ] | [W37](roadmap/11-deployment-and-operations/README.md#w37) | M11 | Instrument health, errors and latency | A controlled local failure produces a useful sanitized log | `w37-instrument-health-errors-and` |
| [ ] | [W38](roadmap/12-performance/README.md#w38) | M12 | Measure the slowest list endpoint | Baseline dataset, command, environment and response distribution | `w38-measure-the-slowest-list-end` |
| [ ] | [W39](roadmap/12-performance/README.md#w39) | M12 | Remove an N+1 query | Query counts at two different page sizes | `w39-remove-an-n-1-query` |
| [ ] | [W40](roadmap/12-performance/README.md#w40) | M12 | Evaluate one database index and one cache policy | An invalidation test and read versus write cost comparison | `w40-evaluate-one-database-index` |
| [ ] | [W41](roadmap/12-performance/README.md#w41) | M12 | Rerun the benchmark and explain variance | Before and after table including any regressions | `w41-rerun-the-benchmark-and-expl` |
| [ ] | [W42](roadmap/13-system-design-and-depth/README.md#w42) | M13 | Draw the single-service architecture and estimate capacity | Request rate assumptions, bottleneck and uncertainty | `w42-draw-the-single-service-arch` |
| [ ] | [W43](roadmap/13-system-design-and-depth/README.md#w43) | M13 | Design for ten times the load | A scaling decision tied to an observed or stated limit | `w43-design-for-ten-times-the-loa` |
| [ ] | [W44](roadmap/13-system-design-and-depth/README.md#w44) | M13 | Compare failure handling and consistency choices | A failure matrix covering database, worker and cache outages | `w44-compare-failure-handling-and` |
| [ ] | [W45](roadmap/13-system-design-and-depth/README.md#w45) | M13 | Write an architecture decision record and a cost model | One chosen approach, two alternatives and explicit cost assumptions | `w45-write-an-architecture-decisi` |
| [ ] | [W46](roadmap/14-portfolio-and-applying/README.md#w46) | M14 | Select three portfolio artifacts and remove stale setup steps | Clean setup checks for each artifact | `w46-select-three-portfolio-artif` |
| [ ] | [W47](roadmap/14-portfolio-and-applying/README.md#w47) | M14 | Draft a technical post on duplicate reservations | Reproducible example and a test readers can run | `w47-draft-a-technical-post-on-du` |
| [ ] | [W48](roadmap/14-portfolio-and-applying/README.md#w48) | M14 | Draft a framework comparison article | Side-by-side files and measured or qualified claims | `w48-draft-a-framework-comparison` |
| [ ] | [W49](roadmap/14-portfolio-and-applying/README.md#w49) | M14 | Prepare a small upstream contribution locally | A focused diff and a draft PR description without submitting it | `w49-prepare-a-small-upstream-con` |
| [ ] | [W50](roadmap/14-portfolio-and-applying/README.md#w50) | M14 | Practice a coding interview and a system design interview | Timed answers, rubric scores and two gaps | `w50-practice-a-coding-interview` |
| [ ] | [W51](roadmap/14-portfolio-and-applying/README.md#w51) | M14 | Rehearse a 15-minute portfolio explanation | A demo outline with fallback screenshots or a tested transcript | `w51-rehearse-a-15-minute-portfol` |
| [ ] | [W52](roadmap/14-portfolio-and-applying/README.md#w52) | M14 | Repeat the entry diagnostic and plan further practice | Evidence links for three projects and an optional application tracker | `w52-repeat-the-entry-diagnostic` |
