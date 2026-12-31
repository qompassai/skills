---
name: dev-sql-testing-write-tests
description: >-
  Write and run pgTAP-class tests for PostgreSQL schemas and queries: constraint behaviour, query contracts, migration up/down verification, and role and row-security probes, split half validation and half adversarial. Use when testing a schema, a migration, a named query, or a grant matrix, or when a database test suite is all happy-path. Trigger keywords: pgTAP, pg_prove, schema test, migration test, up/down, constraint test, throws_ok.
license: MIT
compatibility: >-
  Requires PostgreSQL on Linux with pgTAP/pg_prove; suites run on a throwaway database built from the migrations under test with a hand-known fixture — never against production data.
metadata:
  origin_lane: language-skills-programme-20261229
---

# SQL testing — pgTAP-class tests for schema and queries

One job: prove a database does what its schema and queries promise,
and prove it refuses what they forbid. The tools are pgTAP-class:
tests written in SQL, run inside the database against the real
catalog and real data, executed by `pg_prove`. Tests live beside
the migrations they cover and run on a throwaway database built
from those migrations — never against production data.

## What gets tested

- **Schema shape:** tables, columns, types, and NULLability exist
  as designed (`has_table`, `has_column`, `col_type_is`,
  `col_not_null` in pgTAP terms).
- **Constraints as behaviour:** each `CHECK`, `UNIQUE`, and
  foreign key is exercised, not just catalogued — a valid row is
  accepted, a violating row is rejected with the constraint's
  error (`throws_ok` naming the expected SQLSTATE / constraint).
- **Query contracts:** each named query returns its declared
  grain, columns, ordering, and row bound on a known fixture;
  results are compared as sets or ordered results (`results_eq`,
  `set_eq`), never by eyeballing output.
- **Migration up/down:** from empty, apply every migration in
  order; at each step the schema tests for that step pass; then
  each migration's undo returns the schema to the prior step's
  tested shape. A migration with no working undo fails here,
  before it can fail in production.
- **Roles and row security:** tests connect or `SET ROLE` as the
  application and reader roles and assert what each can and
  cannot do — the grant matrix is behaviour, not documentation.

## The project split — half validation, half adversarial

By count of intent, half the suite is validation and half is
adversarial. A suite that is all validation is half done.

- **Validation half:** legitimate rows insert and read back;
  constraints accept boundary-valid values (zero money, the
  maximum-length name, the earliest legal timestamp); queries
  return exactly the fixture's expected rows in contract order;
  migration up reaches the designed schema and down restores
  the prior one.
- **Adversarial half:** violating rows attack every constraint —
  NULL into a `NOT NULL` column, a duplicate into a `UNIQUE`, an
  orphan into a foreign key, a negative amount against a `CHECK`.
  Queries are fed hostile parameters: NULL parameters, values
  that would widen the result if concatenated instead of bound,
  and ordering ties that expose a missing tiebreaker. Roles are
  probed for writes and denylisted reads they must be denied.
  Migration tests attack order: applying a later migration
  before its predecessor, and re-running a migration, must fail
  loudly or be proven idempotent by design — never silently
  corrupt.

## Procedure

1. Build the test database from migrations on a throwaway
   server or schema; load a small, named fixture whose expected
   results are known by hand.
2. Write the validation tests for one schema element or query,
   run `pg_prove`, observe them pass.
3. Write the adversarial counterparts in the same pass — every
   constraint and contract gets its attack before the work is
   called done.
4. Exercise migration up/down as its own test file: up in order,
   shape assertions at each step, down in reverse, shape
   assertions again.
5. Run role tests last, as the roles themselves, so a grant
   regression fails the suite.

Keep tests deterministic: fixed fixture data, explicit ordering
in every comparison, no dependence on wall-clock time or on
physical row order. One behaviour per test function, named for
the contract it pins (`orders_reject_negative_total`).

Dynamic loading: the default surface is pgTAP plus `pg_prove`.
Load `dev-sql-tiger-style-apply-tiger-style` when a failure turns
on a contract question (NULL discipline, determinism, bounds);
load the red-team skill (`dev-sql-redteam-attack-data`) only
when a test failure suggests a real attack path worth a full
adversarial pass — testing proves contracts, red-teaming hunts
breaches.

## Gate

- `pg_prove` over the whole suite on a database built fresh
  from migrations: zero failures, with the test count reported.
- Validation / adversarial counts reported; a lopsided suite is
  named as half done, not passed over.
- Migration up/down test file green from empty and from the
  previous release's schema.
- `sqruff lint` clean on the test SQL.

## Pitfalls

- **Catalogue-only constraint tests** — `has_check` proves a
  constraint exists, not that it fires. Catch: insert the
  violating row and assert the rejection.
- **Testing on production-shaped data** — shared, mutable data
  makes tests order-dependent and flaky. Catch: throwaway
  database, hand-known fixture.
- **Comparing unordered results** — a query without a contract
  `ORDER BY` passes today and flakes tomorrow. Catch: ordered
  comparisons, and a tie fixture that exposes missing
  tiebreakers.
- **Weakening a failing test to land** — never. A test that
  contradicts the intended contract is a design question to
  surface, not an obstacle to remove.

## Outputs

- Artefact: the pgTAP-class test suite beside the migrations it covers — schema shape, constraint behaviour, query contracts, migration up/down, and role/row-security probes, split half validation and half adversarial — landed in the project tree the procedure names.
- Verification: the pg_prove run over the whole suite on a database built fresh from migrations: zero failures, with the test count reported; a gate number quoted without its run artefact is not a gate.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.
