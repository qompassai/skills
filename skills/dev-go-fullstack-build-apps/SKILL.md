---
name: dev-go-fullstack-build-apps
description: >-
  Build a complete Go application end to end: HTTP services with
  net/http, command-line tools, the domain layer between them, and
  the data layer (database/sql with explicit queries, bounded
  connections, migrations as plain files), with tests wired from
  day one and bounded worker patterns for background work. Use when
  scaffolding, extending, or restructuring a Go service, CLI, or
  full-stack app, or when a Go project needs its layers, entry
  points, or build/test gates put in estate shape. Trigger
  keywords: Go service, net/http handler, Go CLI, database/sql,
  go.mod layout, worker pool, graceful shutdown.
license: MIT
compatibility: >
  Requires the Go toolchain at the version the project's go.mod declares, with module downloads pinned by go.mod/go.sum (never @latest for a shipped dependency), and gofmt/go vet available. Gate commands run locally and bounded; no artefact is claimed from a build that was not run.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# Go full-stack — build apps in Go idiom, estate shape

One job: a Go app whose whole stack — entry points, HTTP surface,
domain logic, data layer, background work, and tests — is laid out
in Go idiom, bounded everywhere, and provable by its gate commands.
Code standard is composed, not restated:
`dev-go-tiger-style-apply-tiger-style` governs contracts, errors,
and bounds; this skill governs the shape of the app those rules
live in.

## Project shape

- One module per deployable (`go.mod` at the root; a workspace
  `go.work` only when several modules genuinely ship together).
- `cmd/<name>/main.go` per binary — thin: parse flags/config,
  build dependencies, call `run()`, translate its error into an
  exit code. No logic in `main`, no `os.Exit` below it (deferred
  cleanup must run).
- `internal/` for everything not meant to be imported elsewhere:
  `internal/httpapi` (handlers, routing, middleware),
  `internal/domain` (business rules, no I/O imports),
  `internal/store` (the data layer), `internal/workers`
  (background jobs). Domain code never imports the HTTP or store
  packages; dependencies point inward and are passed in as narrow
  interfaces at the consumer boundary.
- Config is constructed once, validated, and immutable after
  construction; secrets arrive by environment or file path, never
  as literals in the tree.

## The layers

1. **Entry / API.** `net/http` with the standard mux (method-and-
   pattern routing on modern Go) or the project's existing router —
   do not add a framework for routing alone. Handlers do exactly:
   bound and decode the request (`http.MaxBytesReader`, a decoder
   that rejects unknown fields), call one domain operation, map
   the typed error to a status, encode the response. Every server
   sets `ReadHeaderTimeout`, `ReadTimeout`, `WriteTimeout`, and
   `IdleTimeout` — an unbounded server is a defect. Middleware is
   a short explicit chain: request ID, recovery that logs and
   returns 500, timeouts, auth.
2. **Domain.** Pure operations on validated inputs, errors as
   values wrapped with `%w`, sentinel/typed errors the API layer
   can map with `errors.Is`/`errors.As` — never string matching.
   Every operation states its bounds: max items, max bytes, max
   duration.
3. **Data.** `database/sql` behind the store package; queries are
   explicit SQL strings in the store, never built by string
   concatenation with user input (parameters only). Pool bounds
   are set, not defaulted: `SetMaxOpenConns`, `SetMaxIdleConns`,
   `SetConnMaxLifetime`, each derived from a stated reason. Every
   query runs under a `context.Context` with a deadline
   (`QueryContext`/`ExecContext`). Rows are always closed and
   `rows.Err()` checked. Migrations are plain, numbered SQL files
   applied in order by one small runner; no ORM.
4. **Background work.** Bounded worker patterns only: a fixed
   worker count fed by a bounded queue, or an errgroup with
   `SetLimit`. Never a goroutine per unbounded input item. Every
   worker selects on `ctx.Done()`, has an owner that waits for it,
   and the app shuts down gracefully: stop accepting, cancel the
   root context, drain with a deadline, then exit.
5. **CLI.** Subcommands dispatch from `main` to testable `run`
   functions taking `io.Writer` for output and returning errors;
   flags via the standard `flag` package or the project's existing
   parser. Usage text is part of the surface and is tested.

## Tests from day one

Tests are scaffolded with the first handler, not added at the end,
in the shape of `dev-go-testing-write-tests`: handler tests through
`net/http/httptest` against the real router, domain tests as table
tests, store tests against a real database instance where one is
cheap (a disposable container-free local instance or an in-repo
fixture), never a mock of the store's own SQL. Half validation,
half adversarial from the first suite.

## Dynamic tool loading

Default surface: `go build`, `go vet`, `go test`, `gofmt`,
`gopls`. Load `delve` only when a failure needs a debugger rather
than a failing test; load migration or load-test tooling only for
the layer being changed.

## Gate

- `gofmt -l .` prints nothing.
- `go vet ./...` clean.
- `go build ./...` succeeds.
- `go test ./... -count=1` passes; HTTP work also passes
  `go test -race ./...` for the touched packages.
- A smoke run: the built binary starts, answers one real request
  (or `--help` for a CLI), and shuts down cleanly on SIGTERM.

## Pitfalls

- **Framework first.** Pulling a web framework, ORM, and DI
  container into a service the standard library covers. Catch:
  each dependency must name what `net/http` / `database/sql`
  cannot do for this app.
- **Goroutine per request item.** Unbounded fan-out inside a
  handler or importer. Catch: bounded queue + fixed workers, or
  errgroup with a limit, every time.
- **Default pool, default server.** Zero-value timeouts and pool
  sizes are unbounded work by another name. Catch: the gate's
  smoke run plus explicit settings in code review.
- **Logic in handlers or main.** Untestable, and the layers rot.
  Catch: handlers decode-call-map; domain holds the rules.
- **String-built SQL.** An injection surface and a correctness
  bug. Catch: parameters only, reviewed at the store boundary.

## Guardrails

- Preconditions: the project shape is settled first — one module per deployable, cmd/<name>/main.go thin, layers placed (httpapi, domain with no I/O imports, data layer) — before features are added.
- Forbidden: logic in main or os.Exit below it; unbounded worker fan-out or unbounded connections; SQL built by string concatenation instead of explicit parameterised queries; a migration applied outside the plain-file migration route.
- Stop conditions: any gate line fails — gofmt lists a file, vet is not clean, build or tests fail, or the smoke run does not answer and shut down cleanly on SIGTERM — the change stops at that line instead of being described as landed.
- Owner-escalation acts: choosing deploy targets and credentials, accepting a known gate failure as a limitation, and approving a schema migration against a live database are the Owner's acts; this skill builds inside the gates and names failures.

## Outputs

- Artefacts: the complete Go application — entry points, HTTP surface, domain layer, data layer with plain-file migrations, bounded background workers, and tests wired from day one — plus the gate evidence (gofmt, vet, build, test and race counts, smoke-run result).
- Homes: the project tree; gate evidence in the calling lane's record.
- Formats: gofmt -l, go vet, go build, go test -count=1 (with -race for HTTP work), and a smoke run that answers one real request (or --help for a CLI) and shuts down cleanly on SIGTERM, per the Gate.
- Verification: the Gate: gofmt prints nothing, vet clean, build succeeds, tests pass (race clean where required), and the smoke run passes — each reported from its own run, not paraphrased.
- Failure output: the failing gate line named with its output — never an app described as built on a partial gate.
