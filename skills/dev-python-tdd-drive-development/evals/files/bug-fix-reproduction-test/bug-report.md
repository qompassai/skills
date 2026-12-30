# Bug report

A counter in this package wraps silently past its documented maximum
instead of failing: incrementing at the maximum returns the minimum
value. Expected: incrementing at the maximum raises the package's
typed OutOfRange error. No test currently covers the maximum.
