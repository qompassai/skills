# Bug report
A counter that should reject values past its maximum instead wraps silently to a small value. Expected: a typed error at the bound. The bound is 1,000,000.
