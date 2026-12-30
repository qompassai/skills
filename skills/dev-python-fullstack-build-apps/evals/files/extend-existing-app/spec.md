# Spec

Existing app: a FastAPI service in src layout, uv-managed, SQLAlchemy
2.0 + Alembic data layer, pytest suite green. Add a new stored field
to the existing item model, expose it in the API response schema, and
serve it on the existing HTML list page. The change must include the
migration and tests at each layer it touches. One production database
has already applied all existing migrations.
