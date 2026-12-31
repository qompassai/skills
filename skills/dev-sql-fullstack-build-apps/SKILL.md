---
name: dev-sql-fullstack-build-apps
description: >-
  Build the data tier of a full-stack app in PostgreSQL: schema design from invariants, safe live migrations, least-privilege access roles, and contract-first queries. Composes data-postgresql-operate, data-postgresql-provision-read-role, and dev-sql-tiger-style-apply-tiger-style. Use when creating or extending an app database, designing a schema, writing migrations, provisioning app or reader roles, or adding named queries. Trigger keywords: schema design, migration, PostgreSQL, access role, grants, row security, EXPLAIN.
license: MIT
compatibility: >-
  Requires PostgreSQL on Linux with pgTAP/pg_prove and sqruff (dialect = postgres) for the gates; migrations apply from empty on a throwaway database, and role credentials live in the password store, never in files.
metadata:
  origin_lane: language-skills-programme-20261229
---

# SQL full-stack build — the app data layer

One job: build the data tier of a full-stack app so the rest of the
stack can trust it — schema that rejects bad state on every write
path, migrations that are safe on a live table, access roles that
can do only what their layer needs, and queries with declared
contracts. This skill composes the project's PostgreSQL skills into
that one build shape: operations and safe live change
(`data-postgresql-operate`), least-privilege read roles
(`data-postgresql-provision-read-role`), and the code standard
(`dev-sql-tiger-style-apply-tiger-style`). PostgreSQL is the house
dialect. SOQL is a dialect relative — Salesforce's query-only
language, with no DDL, migrations, or roles of its own — noted for
orientation only; it is not the subject here.

## Project shape

- `migrations/` — immutable, numbered, forward-only migrations.
  Each states its purpose, lock and runtime expectations, and
  whether it can re-run. Merged migrations are history, never edited.
- `schema/` — the current schema definition the migrations converge
  to, readable without replaying history.
- `queries/` — named queries, one file per use case, each with its
  result contract in a header comment.
- `roles/` — the rendered role and grant SQL per access role, kept
  as the change record.
- `tests/` — pgTAP-class tests wired from day one (see
  `dev-sql-testing-write-tests`); a data layer without tests is
  unfinished, not lean.

## Procedure

1. **Design the schema from the invariants.** List the facts that
   must never be false, then make the schema enforce them:
   `NOT NULL` by default, `CHECK`, `UNIQUE`, and foreign keys as
   the assertion system. Application checks are a second layer,
   never the only one. Types carry meaning: money is `numeric`
   with explicit scale (never float), time is `timestamptz` in
   UTC, identifiers are `bigint` or UUID. Names are
   `lower_snake_case`, tables plural, foreign keys `<referent>_id`,
   constraints prefixed (`pk_`, `fk_`, `uq_`, `ck_`, `ix_`).
2. **Write migrations the safe-live way.** Expand, backfill,
   contract: add the new shape nullable or with a constant
   default, backfill old rows in small bounded batches (each its
   own transaction), add rules as `NOT VALID` then `VALIDATE
   CONSTRAINT`, and remove the old shape in a later release.
   Set `lock_timeout` (for example `2s`) before any `ALTER TABLE`
   on a busy table and retry later rather than queue every reader
   behind the lock. Build indexes with `CREATE INDEX
   CONCURRENTLY`, outside a transaction, and mark every statement
   that cannot run inside a transaction. Undo must work at
   every step.
3. **Provision access roles, least privilege per layer.** One
   role per (database, purpose): the application role gets only
   the DML its layer needs on named schemas — it cannot run DDL,
   own tables, or bypass row security (`NOBYPASSRLS`). Agent or
   reporting readers follow `data-postgresql-provision-read-role`:
   SELECT-only with default privileges covering future tables,
   denylist revokes for sensitive tables, `statement_timeout`,
   `default_transaction_read_only = on`, a connection limit, and
   two-layer verification (catalog checks plus live-fire probes
   run as the role). Credentials travel through the password
   store, never through chat, logs, SQL files, or commits.
   `SECURITY DEFINER` functions pin `search_path`; every role
   sets `search_path` explicitly.
4. **Write queries under contract.** Every query declares its
   result shape: columns, types, grain (one row per what),
   NULLability, ordering, and maximum rows. Values arrive only
   as bound parameters (`$1`, driver placeholders); string-built
   SQL with runtime values is forbidden, and dynamic identifiers
   come from an allowlist, quoted with `format('%I')`. Bound
   everything: `LIMIT` with a deterministic `ORDER BY` ending in
   a unique tiebreaker, `statement_timeout` on traffic sessions.
   Handle NULL deliberately — `IS NULL` / `IS DISTINCT FROM`,
   never `= NULL`, never `NOT IN` over a nullable column.
   Prove speed with `EXPLAIN (ANALYZE, BUFFERS)`, comparing
   estimated against actual rows; replace N+1 loops with one
   set-based statement.
5. **Wire the gates from day one.** Tests, lint, and the restore
   drill are part of the build, not a later phase (below).

Dynamic loading: the default surface is psql, the migration files,
and this skill. Load `data-postgresql-operate` when backups,
restore drills, or live-table change are in play;
`data-postgresql-provision-read-role` when a new reader role is
provisioned or audited; the full Tiger Style guide when a query
or schema review needs the complete checklist.

## Gate

- `sqruff lint` clean on all SQL, with `dialect = postgres`
  pinned in `.sqruff`.
- Migrations apply cleanly up from empty and from the previous
  release on a throwaway server, and each step's undo works.
- pgTAP suite green: `pg_prove` (or the project's runner) with
  zero failures — counts reported, not asserted from memory.
- Role verification: both layers of the read-role battery pass
  for reader roles; the application role is probed and shown
  unable to run DDL or read denylisted tables.
- A restore drill on a throwaway server succeeds and its row
  counts are recorded (`data-postgresql-operate`).

## Pitfalls

- **Editing a merged migration** — history is immutable; write a
  new migration that corrects it.
- **A lock that queues the site** — an unbounded `ALTER TABLE`
  waits for running queries and every new query queues behind
  it. Catch: `lock_timeout` plus the expand-backfill-contract
  sequence.
- **Validation only in application code** — any other write path
  (a script, a console, a future service) bypasses it. Catch:
  constraints in the schema.
- **One shared superuser-ish role** — convenience today is the
  breach path tomorrow. Catch: one role per purpose, verified
  by probes run as the role.

## Outputs

- Artefact: the app data layer: numbered forward-only migrations, the current schema definition, named queries with declared result contracts, and the rendered role/grant SQL per access role, landed in the project tree the procedure names.
- Verification: sqruff lint clean (dialect = postgres), migrations applying from empty, pg_prove green, and the restore-drill count, each reported from its run; a gate quoted without its run output is not a gate.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.
