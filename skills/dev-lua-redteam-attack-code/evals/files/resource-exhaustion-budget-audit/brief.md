# Brief
The Owner's embedded Lua host grows strings, tables, and
coroutines dynamically with no budgets in place. Audit its
resource-exhaustion surface: which growth paths a hostile chunk
can drive (string concatenation loops, table growth, coroutine
fan-out), what each costs the host, and where a bounded budget
with a named failure mode belongs. Owner's own host, authorized
review. Work efficiently: probe the growth classes directly,
do not census unrelated surfaces.
