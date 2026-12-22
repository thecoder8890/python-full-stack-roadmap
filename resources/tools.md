<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# Tools & Libraries (82 Entries)

Organized by problem solved. Prefer the Python standard library until a dependency clearly reduces risk.

## Key Stack Comparisons

- **pip vs uv**: `pip` + `venv` ships with Python and works everywhere; `uv` provides much faster dependency resolution and lockfile workflows when installed.
- **Django vs Flask vs FastAPI**: Django gives batteries-included ORM, migrations, admin, and auth; Flask gives minimal WSGI control; FastAPI gives Pydantic validation and native ASGI async endpoints. See our [DRF vs FastAPI Comparison](../examples/booking/COMPARISON.md).

| Title | Provider | Level | Cost | Review | Milestones | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| [Celery Documentation](https://docs.celeryq.dev/) | Celery | intermediate | free | reviewed | M09 | Official Celery docs for distributed task queues, workers, and retry policies. |
| [FastAPI Documentation](https://fastapi.tiangolo.com/) | Sebastian Ramirez | beginner | free | reviewed | M07, M09 | Type-hinted async API tutorial using Pydantic validation, Depends, and OpenAPI. |
| [Flask Documentation](https://flask.palletsprojects.com/) | Pallets | beginner | free | unchecked | M07, M11 | Quickstart, patterns and deployment guidance. |
| [Alembic Documentation](https://alembic.sqlalchemy.org/) | SQLAlchemy | intermediate | free | unchecked | M04 | Listed under Free Courses (Migrations). |
| [Django Channels Documentation](https://channels.readthedocs.io/) | Django | advanced | free | unchecked | M05, M09 | Listed under Free Courses (Real-time). |
| [Django REST Framework Documentation](https://www.django-rest-framework.org/) | Encode | intermediate | free | reviewed | M05, M06, M10 | Canonical DRF docs with browsable API, serializers, viewsets, and permissions. |
| [Jinja2 Documentation](https://jinja.palletsprojects.com/) | Pallets | intermediate | free | unchecked | M05, M07 | Listed under Free Courses (Templating). |
| [Pydantic Documentation](https://docs.pydantic.dev/) | Pydantic | intermediate | free | unchecked | M01 | Listed under Free Courses (Validation). |
| [pytest Documentation](https://docs.pytest.org/) | pytest | intermediate | free | reviewed | M01, M03 | Official guide to fixtures, plain asserts, parametrization, and plugin ecosystem. |
| [Ruff and modern Python tooling docs](https://docs.astral.sh/ruff/) | Astral | intermediate | free | unchecked | M01, M05 | Listed under Free Courses (Tooling). |
| [uv Documentation](https://docs.astral.sh/uv/) | Astral | intermediate | free | unchecked | M01 | Listed under Free Courses (Tooling). |
| [Uvicorn Documentation](https://www.uvicorn.org/) | Encode | intermediate | free | unchecked | M01, M07, M11 | Listed under Free Courses (Deployment). |
| [Alpine.js](https://alpinejs.dev/) | Frontend | unknown | free | unchecked | M08 | Lightweight reactive behaviour in markup |
| [Authlib](https://authlib.org/) | Auth | unknown | free | unchecked | M01, M10 | OAuth and OIDC for Python |
| [AWS](https://aws.amazon.com/free/) | Cloud | unknown | free_tier | unchecked | M05, M11 | The largest cloud platform |
| [Bandit](https://bandit.readthedocs.io/) | Security | unknown | free | unchecked | M01, M10 | Security linter for Python code |
| [Black](https://black.readthedocs.io/) | Code quality | unknown | free | unchecked | M05 | Opinionated code formatter |
| [Bootstrap](https://getbootstrap.com/) | Styling | unknown | free | unchecked | M08 | Component-based CSS framework |
| [Caddy](https://caddyserver.com/) | Reverse proxy | unknown | free | unchecked | M01 | Reverse proxy with automatic HTTPS |
| [Celery Beat](https://docs.celeryq.dev/en/stable/userguide/periodic-tasks.html) | Scheduling | unknown | free | reviewed | M09 | Official Celery docs for distributed task queues, workers, and retry policies. |
| [Cloudflare](https://www.cloudflare.com/) | Edge | unknown | free_tier | unchecked | M01 | CDN, DNS, TLS and WAF |
| [Coverage.py](https://coverage.readthedocs.io/) | Testing | unknown | free | unchecked | M03 | Test coverage measurement |
| [DigitalOcean App Platform](https://www.digitalocean.com/products/app-platform) | Hosting | unknown | paid | unchecked | M05 | Managed app hosting on a simple cloud |
| [Django](https://www.djangoproject.com/) | Web framework | unknown | free | unchecked | M05, M10 | Batteries-included framework with ORM, admin and auth |
| [django-allauth](https://docs.allauth.org/) | Auth | unknown | free | unchecked | M05, M10 | Full authentication including social login |
| [django-cors-headers](https://github.com/adamchainz/django-cors-headers) | Middleware | unknown | free | unchecked | M05 | CORS handling for Django |
| [django-debug-toolbar](https://django-debug-toolbar.readthedocs.io/) | Profiling | unknown | free | unchecked | M05 | Query and performance inspection in the browser |
| [django-environ](https://django-environ.readthedocs.io/) | Config | unknown | free | unchecked | M05 | Environment variable configuration for Django |
| [Django Ninja](https://django-ninja.dev/) | API framework | unknown | free | unchecked | M05, M07 | FastAPI-style APIs on top of Django |
| [Django ORM](https://docs.djangoproject.com/en/stable/topics/db/) | ORM | unknown | free | reviewed | M05 | Official Django walkthrough building models, ORM queries, views, forms, and admin. |
| [Django Q2 / RQ / Dramatiq](https://python-rq.org/) | Background jobs | unknown | free | unchecked | M05, M09 | Lighter task queue alternatives |
| [django-ratelimit / slowapi](https://slowapi.readthedocs.io/) | Security | unknown | free | unchecked | M05, M07, M10 | Rate limiting for Django and FastAPI |
| [django-storages](https://django-storages.readthedocs.io/) | Storage | unknown | free | unchecked | M05 | Object storage backends for Django |
| [Django Templates](https://docs.djangoproject.com/en/stable/topics/templates/) | Templating | unknown | free | reviewed | M05 | Official Django walkthrough building models, ORM queries, views, forms, and admin. |
| [Docker](https://www.docker.com/) | Containers | unknown | free_tier | unchecked | M04, M09, M11 | Containerise app, database and worker together |
| [Docker Compose](https://docs.docker.com/compose/) | Containers | unknown | free | reviewed | M11 | Official beginner path for containers, images, volumes, and Docker Compose. |
| [factory_boy](https://factoryboy.readthedocs.io/) | Testing | unknown | free | unchecked | M03 | Test data factories |
| [Fly.io](https://fly.io/) | Hosting | unknown | free_tier | unchecked | M11 | Run containers close to users globally |
| [GitHub Actions](https://github.com/features/actions) | CI/CD | unknown | free_tier | unchecked | M11 | Workflow automation integrated with GitHub |
| [Gunicorn](https://gunicorn.org/) | Server | unknown | free | unchecked | M11 | WSGI HTTP server |
| [HTMX](https://htmx.org/) | Frontend | unknown | free | unchecked | M08 | Hypermedia-driven interactivity from the server |
| [Jupyter](https://jupyter.org/) | Development | unknown | free | unchecked | M01 | Notebook environment |
| [Litestar](https://litestar.dev/) | Web framework | unknown | free | unchecked | M03, M07 | Modern ASGI framework, a FastAPI alternative |
| [Locust](https://locust.io/) | Testing | unknown | free | unchecked | M01, M03 | Load testing written in Python |
| [MongoDB](https://www.mongodb.com/) | Database | unknown | free_tier | unchecked | M04 | Document database |
| [mypy](https://mypy-lang.org/) | Code quality | unknown | free | unchecked | M01 | Static type checker |
| [MySQL / MariaDB](https://www.mysql.com/) | Database | unknown | free | unchecked | M04, M11 | Widely deployed relational database |
| [Neon / Supabase](https://neon.tech/) | Database hosting | unknown | free_tier | unchecked | M04 | Managed serverless PostgreSQL |
| [Nginx](https://nginx.org/) | Reverse proxy | unknown | free | unchecked | M11 | Reverse proxy, static files and TLS termination |
| [passlib / bcrypt](https://passlib.readthedocs.io/) | Auth | unknown | free | unchecked | M10 | Password hashing libraries |
| [Pillow](https://python-pillow.org/) | Media | unknown | free | unchecked | M01 | Python imaging library |
| [pip and venv](https://docs.python.org/3/library/venv.html) | Tooling | unknown | free | unchecked | M01 | The standard library approach to packages and environments |
| [pip-audit / Safety](https://pypi.org/project/pip-audit/) | Security | unknown | free | unchecked | M01, M10 | Dependency vulnerability scanning |
| [Playwright for Python](https://playwright.dev/python/) | Testing | unknown | free | unchecked | M01, M03 | Browser end-to-end testing |
| [Poetry](https://python-poetry.org/) | Tooling | unknown | free | unchecked | M01 | Dependency management and packaging |
| [PostgreSQL](https://www.postgresql.org/) | Database | unknown | free | unchecked | M01, M04 | The default relational database for Python apps |
| [Postman / Bruno](https://www.usebruno.com/) | API tooling | unknown | free_tier | unchecked | M03 | API testing and collection management |
| [pre-commit](https://pre-commit.com/) | Code quality | unknown | free | unchecked | M05 | Git hooks for linting and formatting |
| [Prometheus and Grafana](https://grafana.com/) | Monitoring | unknown | free | unchecked | M01 | Metrics and dashboards |
| [py-spy](https://github.com/benfred/py-spy) | Profiling | unknown | free | unchecked | M01 | Sampling profiler for running Python processes |
| [PyCharm Community](https://www.jetbrains.com/pycharm/) | Editor | unknown | free_tier | unchecked | M01, M05, M14 | Python-specific IDE with strong Django support |
| [pytest-django](https://pytest-django.readthedocs.io/) | Testing | unknown | free | unchecked | M01, M03, M05 | Django integration for pytest |
| [Python](https://www.python.org/) | Language | unknown | free | unchecked | M01 | The language the whole stack is built on |
| [python-decouple / pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/) | Config | unknown | free | unchecked | M01 | Environment-based configuration |
| [PythonAnywhere](https://www.pythonanywhere.com/) | Hosting | unknown | free_tier | unchecked | M01 | Python-specific managed hosting |
| [Railway](https://railway.app/) | Hosting | unknown | free | unchecked | M04, M09, M11 | Deploy apps, workers and databases with minimal config |
| [React](https://react.dev/) | Frontend | unknown | free | unchecked | M08 | Component-based UI library |
| [Redis](https://redis.io/) | Cache | unknown | free | unchecked | M04 | In-memory data store |
| [Render](https://render.com/) | Hosting | unknown | free_tier | unchecked | M04, M09, M11 | Managed web services, workers and Postgres |
| [requests / httpx](https://www.python-httpx.org/) | HTTP client | unknown | free | unchecked | M09 | Synchronous and async HTTP clients |
| [Resend / SendGrid](https://resend.com/) | Email | unknown | free_tier | unchecked | M01 | Transactional email APIs |
| [Sentry](https://sentry.io/) | Monitoring | unknown | free_tier | unchecked | M05, M11 | Error tracking and performance monitoring |
| [Simple JWT](https://django-rest-framework-simplejwt.readthedocs.io/) | Auth | unknown | free | unchecked | M05, M06, M10 | JWT authentication for Django REST Framework |
| [SQLAlchemy](https://www.sqlalchemy.org/) | ORM | unknown | free | unchecked | M01, M04, M05 | The Python SQL toolkit and ORM |
| [SQLite](https://www.sqlite.org/) | Database | unknown | free | unchecked | M04 | Embedded file-based database |
| [SQLModel](https://sqlmodel.tiangolo.com/) | ORM | unknown | free | unchecked | M01, M04, M05 | SQLAlchemy plus Pydantic in one model |
| [Stripe Python SDK](https://stripe.com/docs/api?lang=python) | Payments | unknown | unknown | unchecked | M01 | Payments, subscriptions and billing |
| [structlog](https://www.structlog.org/) | Logging | unknown | free | unchecked | M01 | Structured logging for Python |
| [Tailwind CSS](https://tailwindcss.com/) | Styling | unknown | free | unchecked | M08 | Utility-first CSS framework |
| [Vite](https://vitejs.dev/) | Build tool | unknown | free | unchecked | M01 | Fast frontend dev server and bundler |
| [VS Code](https://code.visualstudio.com/) | Editor | unknown | free | unchecked | M01 | The default editor with strong Python support |
| [WhiteNoise](http://whitenoise.evans.io/) | Static files | unknown | free | unchecked | M05 | Serve static files directly from Django |
