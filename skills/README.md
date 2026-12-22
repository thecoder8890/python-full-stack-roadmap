<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Python Full Stack Skills Matrix (99 Skills)

Preserves the source classifications: **18 Foundation**, **74 Core**, and **7 Advanced** skills. Reading a tutorial alone does not earn completion credit—each skill requires an observable evidence task.

> **Optional branches**: Flask, React, HTMX/Alpine, and Tailwind/Bootstrap skills are marked *(Optional branch)* so beginners can focus on the core Python + Django/DRF + FastAPI + PostgreSQL path first.

## Python Core

| ID | Level | Skill | Observable Evidence Task | Milestone |
| --- | --- | --- | --- | --- |
| `skill-python-core-syntax-data-types-control-flow` | Foundation | Syntax, data types, control flow | Parse three valid bookings and reject an empty room without losing leading zeros. | [M01](../roadmap/01-python-properly/README.md) |
| `skill-python-core-functions-args-kwargs-scope` | Foundation | Functions, args, kwargs, scope | Separate parsing from printing and test positional and keyword calls. | [M01](../roadmap/01-python-properly/README.md) |
| `skill-python-core-comprehensions-and-generators` | Core | Comprehensions and generators | Stop a CSV generator after three matches and count lines consumed. | [M01](../roadmap/01-python-properly/README.md) |
| `skill-python-core-oop-classes-inheritance-dunder-methods` | Foundation | OOP: classes, inheritance, dunder methods | Represent a slot as a value object and check equality and readable output. | [M01](../roadmap/01-python-properly/README.md) |
| `skill-python-core-decorators-and-closures` | Core | Decorators and closures | Wrap a service function with timing while preserving its name and return value. | [M01](../roadmap/01-python-properly/README.md) |
| `skill-python-core-context-managers-and-with` | Core | Context managers and with | Show cleanup after a deliberate exception in a temporary file operation. | [M01](../roadmap/01-python-properly/README.md) |
| `skill-python-core-exceptions-and-custom-error-types` | Foundation | Exceptions and custom error types | Map a domain conflict to a specific exception without hiding unrelated errors. | [M01](../roadmap/01-python-properly/README.md) |
| `skill-python-core-type-hints-and-mypy` | Core | Type hints and mypy | Catch a possible missing booking with a static type check and fix it. | [M01](../roadmap/01-python-properly/README.md) |
| `skill-python-core-the-standard-library-collections-itertools-d` | Core | The standard library (collections, itertools, datetime, pathlib) | Group reservations using collections and produce a report using pathlib and csv. | [M01](../roadmap/01-python-properly/README.md) |
| `skill-python-core-virtual-environments-and-dependency-manageme` | Foundation | Virtual environments and dependency management | Rebuild the CLI environment from documented dependencies on a clean checkout. | [M01](../roadmap/01-python-properly/README.md) |
| `skill-python-core-async-await-and-asyncio` | Core | async/await and asyncio | Run two simulated I/O waits concurrently and cancel one with cleanup. | [M01](../roadmap/01-python-properly/README.md) |
| `skill-python-core-the-gil-and-concurrency-options` | Advanced | The GIL and concurrency options | Choose between a process, thread and coroutine for three tasks and state interpreter assumptions. | [M01](../roadmap/01-python-properly/README.md) |
| `skill-python-core-testing-with-pytest-fixtures-parametrize-moc` | Core | Testing with pytest (fixtures, parametrize, mocks) | Parametrize valid, invalid and duplicate CSV inputs with isolated fixtures. | [M01](../roadmap/01-python-properly/README.md) |
| `skill-python-core-packaging-pyproject-toml-and-project-structu` | Core | Packaging, pyproject.toml and project structure | Install the built wheel in an empty environment and invoke the console entry point. | [M01](../roadmap/01-python-properly/README.md) |

## Web Fundamentals

| ID | Level | Skill | Observable Evidence Task | Milestone |
| --- | --- | --- | --- | --- |
| `skill-web-fundamentals-how-the-web-works-dns-http-request-life` | Foundation | How the web works (DNS, HTTP, request lifecycle) | Trace a browser request through name resolution, connection and application response. | [M02](../roadmap/02-the-web-and-your-tools/README.md) |
| `skill-web-fundamentals-http-methods-status-codes-headers` | Foundation | HTTP methods, status codes, headers | Compare GET, POST and DELETE behavior including a repeated cancellation. | [M02](../roadmap/02-the-web-and-your-tools/README.md) |
| `skill-web-fundamentals-wsgi-and-asgi` | Core | WSGI and ASGI | Explain which deployment interface supports a long-lived connection in the selected stack. | [M02](../roadmap/02-the-web-and-your-tools/README.md) |
| `skill-web-fundamentals-cors-and-same-origin-policy` | Core | CORS and same-origin policy | Show how a browser origin differs by port and why a command-line client behaves differently. | [M02](../roadmap/02-the-web-and-your-tools/README.md) |
| `skill-web-fundamentals-cookies-sessions-and-tokens` | Core | Cookies, sessions and tokens | Trace login, authenticated access and logout without logging credentials. | [M02](../roadmap/02-the-web-and-your-tools/README.md) |
| `skill-web-fundamentals-templating-and-server-side-rendering` | Core | Templating and server-side rendering | Render a slot list and verify escaping of a room name containing punctuation. | [M02](../roadmap/02-the-web-and-your-tools/README.md) |

## Django

| ID | Level | Skill | Observable Evidence Task | Milestone |
| --- | --- | --- | --- | --- |
| `skill-django-project-structure-apps-settings` | Foundation | Project structure, apps, settings | Split domain code from environment settings and explain startup imports. | [M05](../roadmap/05-django-core/README.md) |
| `skill-django-models-and-the-orm` | Foundation | Models and the ORM | Create a room and query its related slots without hard-coded primary keys. | [M05](../roadmap/05-django-core/README.md) |
| `skill-django-migrations-and-schema-evolution` | Core | Migrations and schema evolution | Apply a migration on empty and populated databases and verify row counts. | [M05](../roadmap/05-django-core/README.md) |
| `skill-django-querysets-select-related-and-prefetch-related` | Core | QuerySets, select_related and prefetch_related | Count queries for related room and booking data at two page sizes. | [M05](../roadmap/05-django-core/README.md) |
| `skill-django-views-function-based-and-class-based` | Core | Views: function-based and class-based | Implement one view two ways and justify which version is easier to maintain. | [M05](../roadmap/05-django-core/README.md) |
| `skill-django-forms-and-validation` | Core | Forms and validation | Reject an invalid slot in a form and show field-level feedback. | [M05](../roadmap/05-django-core/README.md) |
| `skill-django-django-admin-customisation` | Core | Django admin customisation | Add an admin filter and keep private user data out of the list display. | [M05](../roadmap/05-django-core/README.md) |
| `skill-django-authentication-permissions-and-custom-user-models` | Core | Authentication, permissions and custom user models | Demonstrate owner access and another user's denial with two fixtures. | [M05](../roadmap/05-django-core/README.md) |
| `skill-django-middleware-and-the-request-response-cycle` | Core | Middleware and the request/response cycle | Attach a request ID and trace its lifetime through success and error responses. | [M05](../roadmap/05-django-core/README.md) |
| `skill-django-signals-and-when-to-avoid-them` | Advanced | Signals and when to avoid them | Replace a hidden side effect with an explicit service call and test ordering. | [M05](../roadmap/05-django-core/README.md) |
| `skill-django-caching-per-view-per-fragment-low-level` | Core | Caching (per-view, per-fragment, low-level) | Invalidate a cached availability view after a successful booking. | [M05](../roadmap/05-django-core/README.md) |
| `skill-django-django-rest-framework-serializers-viewsets-router` | Core | Django REST Framework: serializers, viewsets, routers | Serialize nested room details without allowing ownership changes. | [M05](../roadmap/05-django-core/README.md) |
| `skill-django-drf-authentication-and-permissions` | Core | DRF authentication and permissions | Prove list filtering and object checks independently. | [M05](../roadmap/05-django-core/README.md) |
| `skill-django-testing-django-testcase-factories-client` | Core | Testing Django (TestCase, factories, client) | Use a reusable user fixture to test an authenticated view. | [M05](../roadmap/05-django-core/README.md) |
| `skill-django-async-django-and-channels` | Advanced | Async Django and channels | Compare polling and an async status update using a disconnect scenario. | [M05](../roadmap/05-django-core/README.md) |

## FastAPI

| ID | Level | Skill | Observable Evidence Task | Milestone |
| --- | --- | --- | --- | --- |
| `skill-fastapi-path-operations-parameters-and-routing` | Core | Path operations, parameters and routing | Validate a path ID and a bounded query parameter in a FastAPI route. | [M07](../roadmap/07-fastapi-and-async/README.md) |
| `skill-fastapi-pydantic-models-and-validation` | Core | Pydantic models and validation | Reject a malformed request and normalize validation details. | [M07](../roadmap/07-fastapi-and-async/README.md) |
| `skill-fastapi-dependency-injection-depends` | Core | Dependency injection (Depends) | Override a dependency in a test and restore it after the test. | [M07](../roadmap/07-fastapi-and-async/README.md) |
| `skill-fastapi-async-endpoints-and-concurrency` | Core | Async endpoints and concurrency | Demonstrate why synchronous database work can delay other async requests. | [M07](../roadmap/07-fastapi-and-async/README.md) |
| `skill-fastapi-automatic-openapi-documentation` | Core | Automatic OpenAPI documentation | Compare the generated API schema against a documented success and error example. | [M07](../roadmap/07-fastapi-and-async/README.md) |
| `skill-fastapi-background-tasks-and-lifespan-events` | Core | Background tasks and lifespan events | Prove startup resources close when the test application exits. | [M07](../roadmap/07-fastapi-and-async/README.md) |
| `skill-fastapi-testing-with-testclient-and-pytest` | Core | Testing with TestClient and pytest | Run the same API test under two dependency configurations. | [M07](../roadmap/07-fastapi-and-async/README.md) |

## Flask

| ID | Level | Skill | Observable Evidence Task | Milestone |
| --- | --- | --- | --- | --- |
| `skill-flask-routing-blueprints-and-app-factory-pattern` | Core | Routing, blueprints and app factory pattern *(Optional branch)* | Create two isolated Flask applications with one shared blueprint. | [M07](../roadmap/07-fastapi-and-async/README.md) |
| `skill-flask-jinja2-templating` | Core | Jinja2 templating *(Optional branch)* | Render a Flask template with safe defaults for missing values. | [M07](../roadmap/07-fastapi-and-async/README.md) |
| `skill-flask-flask-extensions-sqlalchemy-migrate-login` | Core | Flask extensions (SQLAlchemy, Migrate, Login) *(Optional branch)* | Configure a Flask extension through the application factory and test isolation. | [M07](../roadmap/07-fastapi-and-async/README.md) |
| `skill-flask-application-context-and-request-context` | Advanced | Application context and request context *(Optional branch)* | Show which operations require an app context and which require a request context. | [M07](../roadmap/07-fastapi-and-async/README.md) |

## Databases

| ID | Level | Skill | Observable Evidence Task | Milestone |
| --- | --- | --- | --- | --- |
| `skill-databases-relational-modelling-and-normalisation` | Foundation | Relational modelling and normalisation | Normalize a repeated room description into a separate relation. | [M04](../roadmap/04-databases-and-sql/README.md) |
| `skill-databases-sql-joins-aggregates-subqueries-window-functio` | Foundation | SQL (joins, aggregates, subqueries, window functions) | Return rooms with zero active reservations using an outer join. | [M04](../roadmap/04-databases-and-sql/README.md) |
| `skill-databases-postgresql-specifics-jsonb-indexes-constraints` | Core | PostgreSQL specifics (JSONB, indexes, constraints) | Compare a typed column with JSONB for a frequently filtered field. | [M04](../roadmap/04-databases-and-sql/README.md) |
| `skill-databases-indexes-and-explain-plans` | Core | Indexes and EXPLAIN plans | Identify scan type and estimated row count in a saved PostgreSQL plan. | [M04](../roadmap/04-databases-and-sql/README.md) |
| `skill-databases-transactions-acid-and-isolation` | Core | Transactions, ACID and isolation | Use two independent transactions to demonstrate the booking invariant. | [M04](../roadmap/04-databases-and-sql/README.md) |
| `skill-databases-sqlalchemy-core-and-orm` | Core | SQLAlchemy Core and ORM | Express the same restricted read in SQLAlchemy Core and ORM syntax. | [M04](../roadmap/04-databases-and-sql/README.md) |
| `skill-databases-alembic-migrations` | Core | Alembic migrations | Apply an Alembic migration and compare the resulting schema with the model. | [M04](../roadmap/04-databases-and-sql/README.md) |
| `skill-databases-connection-pooling` | Core | Connection pooling | Calculate a connection budget across workers and verify sessions close. | [M04](../roadmap/04-databases-and-sql/README.md) |
| `skill-databases-redis-for-caching-and-sessions` | Core | Redis for caching and sessions | Document cache expiry and prove the database remains authoritative on a stale hit. | [M04](../roadmap/04-databases-and-sql/README.md) |

## Frontend

| ID | Level | Skill | Observable Evidence Task | Milestone |
| --- | --- | --- | --- | --- |
| `skill-frontend-html-and-css-fundamentals` | Foundation | HTML and CSS fundamentals | Build an accessible form with readable labels and a narrow-screen layout. | [M08](../roadmap/08-frontend-enough-to-ship/README.md) |
| `skill-frontend-javascript-essentials-dom-fetch-async` | Foundation | JavaScript essentials (DOM, fetch, async) | Handle a non-success fetch response and restore interactive controls. | [M08](../roadmap/08-frontend-enough-to-ship/README.md) |
| `skill-frontend-htmx-or-alpine-js` | Core | HTMX or Alpine.js *(Optional branch)* | Update a slot list with a partial response while preserving focus. | [M08](../roadmap/08-frontend-enough-to-ship/README.md) |
| `skill-frontend-tailwind-or-bootstrap` | Core | Tailwind or Bootstrap *(Optional branch)* | Recreate one form with a CSS utility or component library and inspect keyboard behavior. | [M08](../roadmap/08-frontend-enough-to-ship/README.md) |
| `skill-frontend-react-basics-and-consuming-a-python-api` | Core | React basics and consuming a Python API *(Optional branch)* | Build an optional React slot component with loading, error and empty states. | [M08](../roadmap/08-frontend-enough-to-ship/README.md) |
| `skill-frontend-template-versus-spa-trade-offs` | Core | Template versus SPA trade-offs | Compare the number of network steps for server rendering and an SPA. | [M08](../roadmap/08-frontend-enough-to-ship/README.md) |

## API Design

| ID | Level | Skill | Observable Evidence Task | Milestone |
| --- | --- | --- | --- | --- |
| `skill-api-design-rest-design-resources-versioning-idempotency` | Foundation | REST design (resources, versioning, idempotency) | Choose resource names and describe a compatible field addition. | [M06](../roadmap/06-django-rest-framework/README.md) |
| `skill-api-design-pagination-filtering-and-sorting` | Core | Pagination, filtering and sorting | Sort tied timestamps deterministically and verify pages do not overlap on a fixed dataset. | [M06](../roadmap/06-django-rest-framework/README.md) |
| `skill-api-design-error-contracts-and-status-semantics` | Core | Error contracts and status semantics | Return the same error shape for equivalent failures in both frameworks. | [M06](../roadmap/06-django-rest-framework/README.md) |
| `skill-api-design-openapi-and-documentation` | Core | OpenAPI and documentation | Validate representative requests and responses against the published schema. | [M06](../roadmap/06-django-rest-framework/README.md) |
| `skill-api-design-webhooks-and-third-party-integration` | Core | Webhooks and third-party integration | Replay a synthetic webhook and confirm a single business effect. | [M06](../roadmap/06-django-rest-framework/README.md) |

## Async &amp; Jobs

| ID | Level | Skill | Observable Evidence Task | Milestone |
| --- | --- | --- | --- | --- |
| `skill-async-jobs-celery-workers-brokers-and-results` | Core | Celery workers, brokers and results | Trace a local task from enqueue through acknowledgment and result recording. | [M09](../roadmap/09-background-work-and-real-time/README.md) |
| `skill-async-jobs-task-retries-idempotency-and-dead-letters` | Core | Task retries, idempotency and dead letters | Retry a transient task and show how a stable event ID prevents repeats. | [M09](../roadmap/09-background-work-and-real-time/README.md) |
| `skill-async-jobs-scheduled-tasks-celery-beat-cron` | Core | Scheduled tasks (Celery Beat, cron) | Run a report twice for one date and verify a single final result. | [M09](../roadmap/09-background-work-and-real-time/README.md) |
| `skill-async-jobs-websockets-and-real-time-channels-fastapi-ws` | Advanced | WebSockets and real-time (Channels, FastAPI WS) | Reconnect a notification client and fetch changes missed while offline. | [M09](../roadmap/09-background-work-and-real-time/README.md) |

## Security

| ID | Level | Skill | Observable Evidence Task | Milestone |
| --- | --- | --- | --- | --- |
| `skill-security-owasp-top-10` | Core | OWASP Top 10 | Map three relevant web risks to defensive tests in this application. | [M10](../roadmap/10-security-and-quality/README.md) |
| `skill-security-sql-injection-and-parameterised-queries` | Foundation | SQL injection and parameterised queries | Use a bound parameter for a room search containing an apostrophe. | [M10](../roadmap/10-security-and-quality/README.md) |
| `skill-security-xss-csrf-and-django-s-protections` | Core | XSS, CSRF and Django's protections | Verify escaped user content and CSRF enforcement on a session-backed form. | [M10](../roadmap/10-security-and-quality/README.md) |
| `skill-security-password-hashing-and-auth-flows` | Foundation | Password hashing and auth flows | Use framework password APIs and verify stored values never appear in responses. | [M10](../roadmap/10-security-and-quality/README.md) |
| `skill-security-secrets-and-environment-configuration` | Foundation | Secrets and environment configuration | Start with missing configuration and verify a useful redacted failure. | [M10](../roadmap/10-security-and-quality/README.md) |
| `skill-security-rate-limiting-and-abuse-prevention` | Core | Rate limiting and abuse prevention | Set an application quota and test its reset with a controlled clock. | [M10](../roadmap/10-security-and-quality/README.md) |
| `skill-security-security-headers-https-and-django-checklist` | Core | Security headers, HTTPS and Django checklist | Review secure settings under a production-style configuration without deploying. | [M10](../roadmap/10-security-and-quality/README.md) |

## Deployment

| ID | Level | Skill | Observable Evidence Task | Milestone |
| --- | --- | --- | --- | --- |
| `skill-deployment-gunicorn-uvicorn-and-process-models` | Core | Gunicorn, uvicorn and process models | Estimate total concurrency from the selected server and worker configuration. | [M11](../roadmap/11-deployment-and-operations/README.md) |
| `skill-deployment-nginx-as-a-reverse-proxy` | Core | Nginx as a reverse proxy | Route two local backends under distinct prefixes and verify forwarded paths. | [M11](../roadmap/11-deployment-and-operations/README.md) |
| `skill-deployment-static-and-media-file-handling` | Core | Static and media file handling | Explain why packaged assets and user uploads need different handling. | [M11](../roadmap/11-deployment-and-operations/README.md) |
| `skill-deployment-docker-and-docker-compose` | Core | Docker and docker-compose | Start both isolated stacks and demonstrate readiness without arbitrary sleeps. | [M11](../roadmap/11-deployment-and-operations/README.md) |
| `skill-deployment-environment-config-and-twelve-factor` | Core | Environment config and twelve-factor | Switch configuration through environment variables without changing application code. | [M11](../roadmap/11-deployment-and-operations/README.md) |
| `skill-deployment-ci-cd-pipelines` | Core | CI/CD pipelines | Run the local equivalent of CI and explain how a failure blocks release. | [M11](../roadmap/11-deployment-and-operations/README.md) |
| `skill-deployment-hosting-railway-render-fly-io-vps-aws` | Core | Hosting (Railway, Render, Fly.io, VPS, AWS) | Compare two hosting options with date-stamped limits or leave costs unknown. | [M11](../roadmap/11-deployment-and-operations/README.md) |
| `skill-deployment-zero-downtime-deploys-and-migrations` | Advanced | Zero-downtime deploys and migrations | Demonstrate old and new application versions reading an expanded schema. | [M11](../roadmap/11-deployment-and-operations/README.md) |

## Operations

| ID | Level | Skill | Observable Evidence Task | Milestone |
| --- | --- | --- | --- | --- |
| `skill-operations-logging-and-structured-logs` | Core | Logging and structured logs | Follow a request ID across components and inspect logs for private fields. | [M14](../roadmap/14-portfolio-and-applying/README.md) |
| `skill-operations-error-tracking-sentry` | Core | Error tracking (Sentry) | Capture a synthetic application error with a local test sink. | [M14](../roadmap/14-portfolio-and-applying/README.md) |
| `skill-operations-performance-profiling-django-debug-toolbar-py` | Core | Performance profiling (django-debug-toolbar, py-spy) | Locate the most expensive step in one measured request. | [M14](../roadmap/14-portfolio-and-applying/README.md) |
| `skill-operations-monitoring-and-alerting` | Core | Monitoring and alerting | Define an actionable alert with a time window and recovery condition. | [M14](../roadmap/14-portfolio-and-applying/README.md) |

## Architecture

| ID | Level | Skill | Observable Evidence Task | Milestone |
| --- | --- | --- | --- | --- |
| `skill-architecture-separation-of-concerns-and-layering` | Core | Separation of concerns and layering | Move the booking invariant out of the view and test it at the service boundary. | [M13](../roadmap/13-system-design-and-depth/README.md) |
| `skill-architecture-system-design-fundamentals` | Core | System design fundamentals | Draw request flow and identify the source of truth for availability. | [M13](../roadmap/13-system-design-and-depth/README.md) |
| `skill-architecture-scaling-statelessness-caching-queues` | Core | Scaling: statelessness, caching, queues | Explain what happens to session state when switching application replicas. | [M13](../roadmap/13-system-design-and-depth/README.md) |
| `skill-architecture-monolith-versus-services` | Core | Monolith versus services | Justify keeping or separating a worker using deployment and failure needs. | [M13](../roadmap/13-system-design-and-depth/README.md) |
| `skill-architecture-multi-tenancy-and-data-isolation` | Advanced | Multi-tenancy and data isolation | Test the same business identifier in two tenants without cross-tenant results. | [M13](../roadmap/13-system-design-and-depth/README.md) |

## Practice

| ID | Level | Skill | Observable Evidence Task | Milestone |
| --- | --- | --- | --- | --- |
| `skill-practice-git-workflow-and-code-review` | Foundation | Git workflow and code review | Write a focused review comment with a failing test and proposed fix. | [M14](../roadmap/14-portfolio-and-applying/README.md) |
| `skill-practice-reading-and-debugging-unfamiliar-code` | Core | Reading and debugging unfamiliar code | Trace an unfamiliar endpoint from route to persistence and reproduce a bug. | [M14](../roadmap/14-portfolio-and-applying/README.md) |
| `skill-practice-documentation-and-readmes` | Core | Documentation and READMEs | Have a fresh checkout follow the documented example without hidden setup. | [M14](../roadmap/14-portfolio-and-applying/README.md) |
| `skill-practice-dsa-fundamentals-in-python` | Core | DSA fundamentals in Python | Compare dictionary lookup with a linear scan for duplicate detection. | [M14](../roadmap/14-portfolio-and-applying/README.md) |
| `skill-practice-estimating-and-scoping-work` | Core | Estimating and scoping work | Split a feature into independently testable increments and state assumptions. | [M14](../roadmap/14-portfolio-and-applying/README.md) |

