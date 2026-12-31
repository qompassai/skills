---
name: dev-typescript-fullstack-build-apps
description: >-
  Build a full-stack TypeScript application in the project shape:
  a pnpm workspace with thin API handlers, a framework-free domain
  layer, bounded parameterised data access, a frontend consuming
  one shared contracts package, and vitest plus Playwright tests
  wired from day one. Covers project shape, layer contracts,
  runtime validation at every boundary, vertical-slice procedure,
  and the tsc, biome, vitest and Playwright gates. Use when
  scaffolding, extending, or restructuring a Node plus frontend
  TypeScript app. Trigger keywords: full-stack TypeScript, Node
  API, frontend, data layer, scaffold, vertical slice.
license: MIT
compatibility: Requires Node and pnpm, TypeScript, biome, vitest and Playwright, and the app's database for data-layer work; gates run locally from a frozen lockfile — no hosted service is required.
metadata:
  origin_lane: language-skills-programme-20261229
---

# TypeScript full-stack — build the whole app, project shape

One job: a TypeScript application that stands up as one coherent
stack — API layer, frontend, data access, and tests wired from day
one — built to the project's tooling idiom, not assembled from
unrelated scaffolds. This skill composes the TypeScript Tiger
Style skill (`dev-typescript-tiger-style-apply-tiger-style`) for
the code standard and the changesets skill
(`dev-typescript-changesets-declare-changes`) for release
bookkeeping; it replaces neither.

## Project shape

- **One workspace, one lockfile.** A pnpm workspace (or the repo's
  declared package manager — never two) with `apps/` for runnable
  surfaces and `packages/` for shared code. ESM throughout; the
  `tsconfig` chain sets `strict`, `noUncheckedIndexedAccess`,
  `exactOptionalPropertyTypes`, `target`, and `rootDir` explicitly
  per the Tiger Style profile.
- **Types cross the wire once.** Shared request/response types live
  in one contracts package imported by both API and frontend.
  Types are erased at runtime, so every external payload is also
  validated at the boundary with a runtime schema (zod or the
  subsystem's declared validator) — a type is never the validation.
- **Tooling from day one:** `tsc --noEmit` in CI-equivalent local
  gates, biome for format and lint, vitest for unit/integration
  tests, Playwright for browser end-to-end. No test setup is a
  later phase.

## Layers

1. **Entry / API layer.** HTTP handlers (the framework of record
   for the app — Fastify, Hono, or the framework the brief names)
   stay thin: parse and validate the request at the boundary,
   call the domain, map the result to a status and body. No
   business rules, no direct database calls in a handler.
2. **Domain layer.** Pure functions and services holding the
   rules: explicit contracts, typed errors as discriminated
   unions or a `Result<T, E>`, named `*_MAX` bounds on loops,
   retries, queues, and payload sizes. No framework imports here;
   the domain is testable without a server.
3. **Data access layer.** One module per store owns its queries
   (the ORM or query builder of record — Prisma, Drizzle, or
   parameterised SQL). Callers never build query strings; every
   query is parameterised, every list is bounded and paginated,
   and migrations are files in the repo, applied in order.
4. **Frontend.** Components consume the contracts package, never
   a hand-copied type. Server state and form state are separate;
   forms validate with the same runtime schemas the API uses.
   Rendering never trusts a payload the boundary did not check.
5. **Tests, wired from day one.** Each layer lands with its tests
   in the same change: domain unit tests, API integration tests
   against a real test database or an in-process server, and at
   least one Playwright path through the primary user flow. The
   project split applies — half validation, half adversarial (see
   `dev-typescript-testing-write-tests`).

## Procedure

1. Scaffold the workspace; pin Node (`.nvmrc` or `engines`) and
   the package manager (`packageManager` field). Install nothing
   global.
2. Lay down the contracts package and the tsconfig chain; get
   `tsc --noEmit` green on empty layers before writing features.
3. Build one vertical slice end to end — one endpoint, one domain
   rule, one query, one screen, its tests — before widening.
   A slice that only exists in one layer is not a slice.
4. Grow slice by slice. Each new endpoint arrives with its
   boundary validation, its bounded data access, and its tests.
5. Declare a changeset for every user-visible change
   (`dev-typescript-changesets-declare-changes`).

## Dynamic tool loading

Default surface: the shell, the editor, `tsc`, biome, and the
test runners. Playwright's browser tooling loads only when an
end-to-end path is being written or run; database tooling loads
only for migration or data-layer work. Nothing else loads by
default.

## Gate

- `pnpm install --frozen-lockfile` succeeds from a clean checkout.
- `pnpm exec tsc --noEmit` clean across the workspace.
- `pnpm exec biome check .` clean.
- `pnpm exec vitest run` green, and `pnpm exec playwright test`
  green for the end-to-end paths.
- A gate number is reported from the run that produced it; a
  layer with no tests is reported as untested, not as passing.

## Pitfalls

- **Types as validation** — trusting a cast or a `satisfies`
  where untrusted JSON enters. Catch: runtime schema at every
  boundary; the type is derived from the schema, not beside it.
- **Fat handlers** — rules and queries creeping into the API
  layer until nothing is testable without a server. Catch: the
  handler calls the domain; the domain imports no framework.
- **String-built queries** — injection and untestable data
  access. Catch: parameterised queries only, one module per
  store.
- **Tests as a later phase** — the suite that never arrives.
  Catch: no slice is done until its tests run in the gate.
- **Two package managers / drifting lockfile** — Catch: one
  manager, `--frozen-lockfile` in the gate.
## Outputs

- Artefact: the full-stack app in the project's own pnpm workspace — thin API handlers, the framework-free domain, the per-store data modules, the shared contracts package, the frontend, and tests for every layer, in the same change.
- Verification: `pnpm install --frozen-lockfile`, `tsc --noEmit`, `biome check`, `vitest run` and `playwright test` results, each reported from the run that produced it.
- Failure output: the failing gate's log excerpt and the named pitfall it matches, reported before any retry; a layer with no tests is reported as untested, not as passing.
