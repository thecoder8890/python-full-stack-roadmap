<!-- Generated from data/*.json by scripts/generate_docs.py. Edit data/ and regenerate. -->

# M05: Django core (Phase 2)

- **Source timeline**: Weeks 12-17 (public weeks: W13, W14, W15, W16, W17)
- **Objective**: Build a server-rendered, authenticated Django booking workflow with migrations, forms, admin, and ownership checks.
- **Prerequisites**: M04
- **Estimated effort**: 8–12 hours/week (setup time separate from practice)

## Why This Milestone Matters

Every exercise in M05 connects back to the shared room-booking domain so you can verify your work with real commands and tests without needing to watch video first.

## Weekly Assignments

### W13

**Assignment**: Create a Django project and configure development settings

- **Evidence to save**: A passing application check and a rendered home page
- **Stable tracker ID**: `w13-create-a-django-project-and`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W14

**Assignment**: Implement models, migrations and seed commands

- **Evidence to save**: A blank database populated twice with stable counts
- **Stable tracker ID**: `w14-implement-models-migrations`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W15

**Assignment**: Create forms, views and server-rendered CRUD

- **Evidence to save**: Happy path plus an invalid form that preserves entered values
- **Stable tracker ID**: `w15-create-forms-views-and-serve`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W16

**Assignment**: Add login, ownership checks and admin search

- **Evidence to save**: Tests proving a second user cannot edit the first user's data
- **Stable tracker ID**: `w16-add-login-ownership-checks-a`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

### W17

**Assignment**: Finish the server-rendered booking flow

- **Evidence to save**: A walkthrough from sign-in to cancellation and a permission test
- **Stable tracker ID**: `w17-finish-the-server-rendered-b`
- **Files to inspect/edit**: Start from [`examples/first-booking/`](../../examples/first-booking/README.md) (Phase 0–1) or [`examples/booking/`](../../examples/booking/COMPARISON.md) (Phase 2–6).
- **Verification command**:
  ```bash
  python3 -m unittest discover -s tests -v
  ```
- **Common mistake**: Treating a passing happy-path run as complete without testing invalid input, permissions, or cleanup.

## Linked Skills

- `skill-django-project-structure-apps-settings` (foundation): Project structure, apps, settings — Split domain code from environment settings and explain startup imports.
- `skill-django-models-and-the-orm` (foundation): Models and the ORM — Create a room and query its related slots without hard-coded primary keys.
- `skill-django-migrations-and-schema-evolution` (core): Migrations and schema evolution — Apply a migration on empty and populated databases and verify row counts.
- `skill-django-querysets-select-related-and-prefetch-related` (core): QuerySets, select_related and prefetch_related — Count queries for related room and booking data at two page sizes.
- `skill-django-views-function-based-and-class-based` (core): Views: function-based and class-based — Implement one view two ways and justify which version is easier to maintain.
- `skill-django-forms-and-validation` (core): Forms and validation — Reject an invalid slot in a form and show field-level feedback.
- `skill-django-django-admin-customisation` (core): Django admin customisation — Add an admin filter and keep private user data out of the list display.
- `skill-django-authentication-permissions-and-custom-user-models` (core): Authentication, permissions and custom user models — Demonstrate owner access and another user's denial with two fixtures.
- `skill-django-middleware-and-the-request-response-cycle` (core): Middleware and the request/response cycle — Attach a request ID and trace its lifetime through success and error responses.
- `skill-django-signals-and-when-to-avoid-them` (advanced): Signals and when to avoid them — Replace a hidden side effect with an explicit service call and test ordering.
- `skill-django-caching-per-view-per-fragment-low-level` (core): Caching (per-view, per-fragment, low-level) — Invalidate a cached availability view after a successful booking.
- `skill-django-django-rest-framework-serializers-viewsets-router` (core): Django REST Framework: serializers, viewsets, routers — Serialize nested room details without allowing ownership changes.

## Linked Projects

- [Personal portfolio with a Django blog](../../projects/django-portfolio-blog/README.md) (`brief`)
- [To-do app with user accounts](../../projects/multi-user-todo/README.md) (`brief`)

## Linked Interview Practice

- [Django — `interview-django-17`](../../interviews/django.md#interview-django-17)
- [Django — `interview-django-18`](../../interviews/django.md#interview-django-18)
- [Django — `interview-django-19`](../../interviews/django.md#interview-django-19)
- [Django — `interview-django-20`](../../interviews/django.md#interview-django-20)
- [Django — `interview-django-21`](../../interviews/django.md#interview-django-21)

## Completion Criterion

Mark `M05` complete only when every weekly evidence artifact above is saved and reproducible from a clean terminal session.

Navigation: [Previous: M04 Databases and SQL](../04-databases-and-sql/README.md) | [Full Roadmap](../../ROADMAP.md) | [Next: M06 Django REST Framework](../06-django-rest-framework/README.md)
