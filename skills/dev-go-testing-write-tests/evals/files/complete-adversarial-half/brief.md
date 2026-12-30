# Brief — complete the adversarial half

The `parseLimit` validator in this Go package has table tests
for valid inputs only. Complete the suite properly: keep the
validation cases, add the adversarial half (empty, at-limit,
past-limit, malformed, wrong-type), assert errors with
errors.Is on the sentinel errors, and add a fuzz target seeded
from the adversarial cases. Run the gates including -race.
