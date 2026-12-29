# P-stack role-to-seat mapping — the fleet edition

The estate replacement for upstream's per-role model rule. Written
and updated by `fleet-pstack-setup`; read by `fleet-pstack-mode`,
`fleet-pstack-swarm`, `fleet-pstack-arena`, and
`fleet-pstack-interrogate` at their trigger time. It is a references
artefact inside the setup skill — never a `~/.cursor/` file.

- defaults: fleet-1
- budget: large (see Budget, below)
- Seats verified: 2026-12-28 by lane grill-s0-adapt — pax-dispatch
  profiles and the Astra 6.3 routes are the fleet's standing seats of
  record; the rose check was run firsthand on primo this session and
  is recorded below with its result.

## Roles

One line per role. Delete a line to fall back to the calling skill's
default. `parent` as a value means the role runs on the calling
session's own model (the estate form of upstream's inherit-parent /
auto aliases).

- feature, refactoring: primo Claude lane via pax-dispatch, orchestrator profile, PAX_MAX_TURNS=150
- bug-fix: primo Claude lane via pax-dispatch, orchestrator profile, PAX_MAX_TURNS=150
- perf-issue: primo Claude lane via pax-dispatch, orchestrator profile, PAX_MAX_TURNS=150
- hillclimb: primo Claude lane via pax-dispatch, orchestrator profile, PAX_MAX_TURNS=150
- judgment and prose: primo Claude lane via pax-dispatch, orchestrator profile, PAX_MAX_TURNS=150
- arena runners: primo Claude lane (orchestrator profile); primo Claude lane (orchestrator profile, divergent brief emphasis); Astra 6.3 seat (primo Codex, CLI slug `gpt-6-astra`, app slug `gpt-6.3-astra`)
- arena cross-judge pool: Astra 6.3 seat (primo Codex, CLI slug `gpt-6-astra`, app slug `gpt-6.3-astra`); primo Claude lane (orchestrator profile)
- swarm workers: primo Claude lane via pax-dispatch, worker profile, high effort, PAX_MAX_TURNS=150
- interrogate reviewers: primo Claude lane (orchestrator profile); Astra 6.3 seat (primo Codex, CLI slug `gpt-6-astra`, app slug `gpt-6.3-astra`); primo Claude lane (worker profile)

## Seat rules

- **Panel order.** The cross-judge pool is ordered other-vendor
  first, as upstream requires: the Astra 6.3 seat is tried before any
  Claude seat, and a judge is never seated from the parent's vendor
  while an other-vendor seat is available. Panel lists set the
  fan-out count, one lane per entry, alias entries included.
- **Verification seat.** Verification always runs on the
  `swarm workers` seat (Claude lane, worker profile, high effort),
  never on the seat that produced the work.
- **Trivial mechanical seat — NO-ROUTE at last check.** Upstream
  gives trivial mechanical edits a cheaper model. The estate route
  would be a rose-served local model (primo, ports 11434 censor /
  11435 games). Checked firsthand 2026-12-28: both ports refuse
  connections and no rose process is listening, so the seat is
  NO-ROUTE. Until a re-check shows a live route, trivial mechanical
  work falls back to the cheapest Claude lane (worker profile,
  PAX_MAX_TURNS=25). Re-run `fleet-pstack-setup` step 1 before
  relying on this seat.
- **Hatch-side work.** A role may run as a Pax subagent on hatch
  instead of a primo lane when the work is hatch-local (citation
  checks, eval authoring, record work). The seat's profile and
  effort guidance carry over.

## Budget

Upstream budgets (large / medium / small) step every role's effort
down a ladder. The fleet form is profile choice plus turn budget:

| Budget | Meaning | Fleet form |
|---|---|---|
| large | full effort, the skill defaults | orchestrator profile for cross-cutting roles, worker profile for bounded roles, PAX_MAX_TURNS=150 |
| medium | one step down | worker profile, PAX_MAX_TURNS=75 |
| small | two steps down | worker profile, PAX_MAX_TURNS=25, narrowest brief that covers the task |

No role exceeds the large form. Panel seats keep their listed form
at every budget; the budget steps the other roles.

## Provenance

Adapted from the default table in upstream `setup-pstack` step 5
(pstack 0.15.51, MIT, cursor/plugins @ 21fd23b1) by lane
grill-s0-adapt, 2026-12-28. Upstream's defaults name commercial
model slugs as history; no commercial slug is a callable seat in
this mapping, and none appears in an operative line above.
