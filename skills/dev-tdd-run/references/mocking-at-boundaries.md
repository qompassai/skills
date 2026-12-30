# Mocking at system boundaries

Project rprojectment of the upstream mocking guidance (credited in
`upstream-provenance.md`), with the project's mock-drift rule attached.

## Where mocks are allowed

Mock only where the system meets something it does not control:

- external APIs (payments, mail, third-party services);
- time and randomness;
- the database or filesystem — sometimes; a real test instance is
  preferred whenever one is cheap to stand up.

Never mock:

- your own modules or classes;
- internal collaborators;
- anything whose behaviour you control — if you control it, test
  through it.

Mocking an internal collaborator is implementation coupling: the test
then pins the current wiring and breaks on any refactor.

## Designing a boundary to be mockable

**Pass dependencies in.** A function that receives its external
client can be handed a test double; a function that constructs the
client internally (reading credentials, opening connections) cannot
be tested without reaching inside it.

**One specific function per external operation.** A boundary shaped
as `get_user(id)`, `list_orders(user_id)`, `create_order(data)` gives
each mock exactly one shape to return and makes it visible which
operations a test exercises. A single generic `fetch(endpoint,
options)` forces conditional logic inside the mock — and conditional
logic in a mock is where drift hides.

## Mock drift

A mock is a claim about the real dependency's behaviour, and the
claim needs its own source of truth, independent of the code under
test:

- a recorded real response;
- the dependency's documentation or published types;
- a contract test run against the real dependency.

A mock invented from what the code *hopes* the dependency does will
happily return shapes the dependency never produces, and the suite
passes against behaviour that does not exist. When a mock and the
real dependency disagree, the mock is wrong until proven otherwise.
