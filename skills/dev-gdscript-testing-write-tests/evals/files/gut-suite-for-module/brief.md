# Brief
An inventory module: `add(item, qty)` accepts quantities 1..99 per stack
and rejects 0, negatives, and quantities past 99 without changing state;
`remove(item, qty)` fails cleanly when the stack holds less than qty;
`load_state(dict)` accepts only dictionaries with the documented keys
and integer values in range. Known-good examples: adding 99 to an empty
stack succeeds; adding 1 more is rejected and the stack stays at 99.
