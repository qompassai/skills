# Spec
Data layer: EF Core over PostgreSQL. Queries: find item by id (absent id returns no result, not an error), list items with a page-size bound of 50 enforced by the query. Migrations exist and must be applied by the test setup.
