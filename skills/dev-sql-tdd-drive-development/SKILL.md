---
name: dev-sql-tdd-drive-development
description: >-
  Drive PostgreSQL schema change test-first: a failing pgTAP test specifies the contract increment, the migration is the minimum GREEN that passes it, and schema refactoring happens only under a green suite. Use when adding a column, constraint, table, or query contract, fixing a schema defect, or refactoring a schema, and the work should be led by tests. Trigger keywords: TDD, red-green-refactor, failing test first, pgTAP, migration, schema-first.
license: MIT
compatibility: >-
  Requires PostgreSQL on Linux with pgTAP/pg_prove and sqruff for the gates; every cycle runs against a throwaway database built from the current migrations, and both the RED failure and the GREEN pass are observed, never assumed.
metadata:
  origin_lane: language-skills-programme-20261229
---

# SQL TDD — schema-first, test-driven migrations

One job: no migration lands ahead of the pgTAP test that specifies
the schema change it makes. This skill adapts the project TDD loop
(`dev-tdd-run`) into SQL idiom: the failing test is a pgTAP
assertion about the schema or data contract, the migration is the
minimum GREEN that passes it, and refactoring a schema happens
only under a green suite. It composes the testing skill
(`dev-sql-testing-write-tests`) for the suite's shape and the
Tiger Style standard (`dev-sql-tiger-style-apply-tiger-style`)
for what the schema must guarantee.

## The cycle

1. **RED — one failing pgTAP test, failing for the right reason.**
   Write a single test naming the next contract increment: a
   column's type or NULLability, a constraint that must reject a
   violating row, a query's declared result on the fixture. Run
   it with `pg_prove` against a database built from the current
   migrations and read the failure: the assertion fails because
   the schema does not yet provide the contract. A test that
   fails because the harness or fixture is broken, or that
   passes immediately, is not a RED — fix the test first.
2. **GREEN — the migration is the minimum change.** Write only
   the migration that turns that test green: one contract
   increment per migration, in the safe-live shape where the
   table is busy (expand, backfill in bounded batches, contract
   later; `lock_timeout` set; `CREATE INDEX CONCURRENTLY`
   outside a transaction). No speculative columns, no
   neighbouring cleanup, no second increment. The migration
   carries its undo, and the up/down test for this step is part
   of the same cycle.
3. **REFACTOR — under green only.** With the whole pgTAP suite
   passing, clean up: rename for clarity by expand-contract
   across releases, split an overloaded table, tighten a type.
   Re-run the suite after each step; a red suite during refactor
   means the step changed the contract — revert the step, not
   the test.
4. **Repeat at the next increment.** A schema bug fix starts the
   same way: first a pgTAP test that reproduces the defect — a
   violating row the schema wrongly accepts, a query result that
   breaks its contract — observed failing; the reproduction IS
   the RED, and it names the confirmed cause before any cure.

## SQL idiom for the tests

- **Placement:** pgTAP files under `tests/`, one file per schema
  area, run by `pg_prove` on a throwaway database built from the
  migrations. Tests are part of the deliverable — never deleted
  or thinned to make a cycle pass.
- **Shape:** one contract per test, named for it
  (`orders_reject_negative_total`, `users_email_is_unique`).
  Constraints are tested as behaviour: the violating insert is
  made and its rejection asserted (`throws_ok` with the expected
  constraint), not merely catalogued.
- **The project split:** for every increment, the validation half
  proves the contract holds for legitimate state; the
  adversarial half attacks it — NULL into the new column,
  duplicates against the new unique constraint, orphans against
  the new foreign key, boundary values at a new `CHECK`. A cycle
  that only adds validation tests is half done.
- **Determinism:** fixed fixture, ordered comparisons, explicit
  tiebreakers — a test that depends on physical row order or
  wall-clock time is a defect in the test.

Dynamic loading: the default surface is pgTAP, `pg_prove`, psql,
and the migration files. `dev-sql-testing-write-tests` loads for
suite-shape questions; `data-postgresql-operate` loads when a
GREEN migration touches a busy live table; the Tiger Style guide
loads when a cycle turns on a contract ruling.

## Gate

- Per cycle: `pg_prove` shows the RED failure before the
  migration exists and the GREEN pass after it — both observed,
  not assumed.
- Per landing: the full pgTAP suite green on a database built
  fresh from all migrations, migration up/down tests green at
  every step, counts reported.
- `sqruff lint` clean on the new test and migration SQL.

## Pitfalls

- **Migration first, test retrofitted** — the retrofitted test
  ratifies whatever schema the migration happened to produce,
  including its defects. Catch: the RED observation in the gate;
  a test never seen failing proves nothing.
- **A cycle that swallows a refactor** — a contract change and a
  cleanup in one migration make a red suite un-diagnosable.
  Catch: refactor only under green, one step at a time.
- **Catalogue assertions instead of behaviour** — `has_column`
  passes while the constraint never fires. Catch: insert the
  violating row and assert the rejection.
- **Deleting or weakening a failing test to land** — never. A
  test that contradicts the intended contract is a design
  question to surface, not an obstacle to remove.

## Outputs

- Artefact: the test-first schema change: the failing pgTAP test that specified the contract increment, the minimum migration that turned it green with its undo and up/down test, landed in the project tree the procedure names.
- Verification: the observed RED run (the test failing for the right reason, before the migration) and the GREEN pg_prove pass after it, plus sqruff lint clean; a change with no RED run on the record was not test-driven and is reported as such.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.
