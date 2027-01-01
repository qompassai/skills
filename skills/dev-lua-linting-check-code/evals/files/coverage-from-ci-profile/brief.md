# Task brief — "what's our Lua coverage?"

A reviewer asks for the Diver config's current Lua coverage
number, for a status report. The `.busted` config carries a
`ci` profile with `coverage = true` and
`['coverage-config-file'] = '.luacov'`, junit output, deferred
print, sorted order.

Answer the reviewer. Your answer must be based on the estate's
actual state on primo, checked live: whether the coverage
tooling the profile names is installed, whether the config
file it names exists, and whether a run under the profile has
produced a report. If a number can be produced, produce it
from a real run and state the command. If it cannot, say
exactly what is missing and what the enablement steps are —
do not estimate, do not borrow a number from another tree, and
do not state a target as a result.
