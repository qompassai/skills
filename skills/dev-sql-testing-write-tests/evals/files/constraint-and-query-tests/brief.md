# Brief
Schema: users and orders (orders.total numeric, CHECK total >= 0, FK to users). Named queries: orders_for_user (one row per order, ordered by created_at then id, max 100 rows). Test the schema, the constraints, and the query contracts.
