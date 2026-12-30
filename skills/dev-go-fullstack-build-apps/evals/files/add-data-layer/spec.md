# Spec — add the data layer

An existing Go service keeps records in a map. Replace it with
a database/sql store: explicit parameterised queries, pool
bounds set with stated reasons, every query under a context
deadline, and numbered plain-SQL migrations applied by a small
runner. The domain layer must not change its interface.
