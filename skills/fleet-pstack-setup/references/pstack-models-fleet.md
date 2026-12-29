# P-stack role-to-seat mapping — the fleet edition

The estate replacement for upstream's per-role model rule. Written
and updated by `fleet-pstack-setup`; read by `fleet-pstack-mode`,
`fleet-pstack-swarm`, `fleet-pstack-arena`, and
`fleet-pstack-interrogate` at their trigger time. It is a references
artefact inside the setup skill — never a `~/.cursor/` file.

- defaults: fleet-1
- budget: large (see Budget, below)
- Seats verified: 2026-12-28 by lane grill-s0-adapt (profile files and
  the Astra 6.3 pin observed); seat attributes re-verified against
  the second-vendor review by lane grill-s0-cure, 2026-12-28 — see
  Seat attributes. The rose check was run firsthand on primo and is
  recorded below with its result: NO-ROUTE.

## Seat attributes — three separate things

A seat is three attributes, and no attribute stands in for another.
The first version of this mapping conflated them; they are stated
separately here, per role, with the values the fleet evidence
actually carries.

- **Permission breadth** — which pax-dispatch Claude profile the
  lane runs under. The `worker` profile is the narrow profile; the
  `orchestrator` profile carries expanded dispatch permissions.
  A profile choice says nothing about model family or effort.
- **Model family** — the `worker` profile resolves to the default
  code family. The `orchestrator` profile resolves to upstream's
  exception family — a different family, not a stronger setting of
  the same one. The Astra 6.3 seat is the second vendor's family.
- **Reasoning effort** — a level on the ladder
  `xhigh > high > medium > low`. Neither Claude profile expresses
  an effort level: both profile files carry no effort setting, so
  every Claude effort value below is a target the fleet cannot yet
  express in the profile — a named gap (see Budget), never a claim
  that the profile carries it. The Astra 6.3 pin's configured effort
  is `medium`, observed firsthand.

**Exception-family rule.** The exception family (the orchestrator
profile's family) is upstream's exception seat, not the generic
cross-cutting default. It is used only under upstream's named
conditions: the Owner named that family for this task, or the
default-family seat failed the same brief's check twice at the
role's top effort. Cross-cutting scope alone does not qualify.
Outside those conditions, a role whose line names the orchestrator
profile for its permissions runs its work on the default family —
the profile supplies the permission breadth, and the family is
recorded as the default family with the exception condition unmet.
Where a lane cannot separate the two (the profile binds them
today), the seat states both values and the binding is named as
the gap it is.

**Concurrency.** pax-dispatch serializes workers under one focus:
one live worker at a time, and a shared-focus conflict defers.
Parallel dispatch is NOT ESTABLISHED on this route. Every panel
below therefore runs **sequentially** — one seat at a time, each
with its own isolated output — as the current degradation. No
panel, swarm, or arena text in this mapping claims parallel
fan-out on the primo route. (Pax subagents on hatch are a separate
route and are not what these lines name.)

## Roles

One entry per role, stating the three attributes. Delete an entry
to fall back to the calling skill's default. `parent` as a value
means the role runs on the calling session's own model (the estate
form of upstream's inherit-parent / auto aliases). Effort values
are the role's starting level at the `large` budget; Budget moves
them.

- feature, refactoring: permissions — orchestrator profile
  (expanded dispatch permissions); family — default code family
  (exception family only under the exception-family rule above);
  effort — xhigh target (UNMEASURED in the profile: no effort
  setting exists; see Budget gap).
- bug-fix: permissions — orchestrator profile; family — default
  code family (exception family only under the exception-family
  rule); effort — xhigh target (UNMEASURED in the profile).
- perf-issue: permissions — orchestrator profile; family —
  default code family (exception family only under the
  exception-family rule); effort — xhigh target (UNMEASURED in
  the profile).
- hillclimb: permissions — orchestrator profile; family — default
  code family (exception family only under the exception-family
  rule); effort — xhigh target (UNMEASURED in the profile).
  Hypotheses run sequentially under the concurrency rule above;
  no parallel hypothesis fan-out is claimed.
- judgment and prose: permissions — worker profile (narrow);
  family — default code family; effort — xhigh starting level,
  lowered one step for judgment work per upstream's
  job-sensitive rule (so `high` for a judgment task at the large
  budget), target only (UNMEASURED in the profile). Naming the
  profile matters: worker and orchestrator resolve to different
  families, so this role is never left as an unspecified
  "Claude lane".
- arena runners: three seats, run sequentially with isolated
  outputs (see Concurrency): (1) permissions — worker profile;
  family — default code family; effort — high target. (2)
  permissions — orchestrator profile; family — exception family,
  seated here deliberately because family diversity inside the
  panel is this seat's purpose (the exception condition for a
  panel seat is the panel's own diversity intent, named here, not
  cross-cutting scope); effort — high target. (3) Astra 6.3 seat
  (primo Codex, CLI slug `gpt-6-astra`, app slug `gpt-6.3-astra`);
  family — second vendor; effort — xhigh is the role's target for
  this seat, but the Astra pin's configured effort is `medium`:
  the seat runs at its configured `medium` until the pin changes,
  and the difference is recorded, not smoothed over. The two
  Claude seats are distinguished by family — that distinction,
  plus the second vendor, is the panel's whole diversity claim;
  nothing stronger is claimed.
- arena cross-judge pool: vendor **exclusion**, not a preference
  order. The judge is never the parent's vendor: a Claude parent
  is judged by the Astra 6.3 seat only; an Astra parent is judged
  by a Claude seat only (worker profile, default family, high
  target). If no eligible other-vendor seat is available, the
  judging step is **skipped with disclosure** — the skip is stated
  in the synthesis note. There is no same-vendor fallback, at any
  position in the pool. An `inherit-parent` / `auto` value never
  judges.
- swarm workers: permissions — worker profile (narrow); family —
  default code family; effort — high target (UNMEASURED in the
  profile: no effort setting exists). Workers run sequentially
  under the concurrency rule above, each with its own isolated
  output. Race and comparison arms carry explicit per-arm
  overrides — permissions, family, and effort named per arm in
  the brief before spawning; an arm with no override takes this
  line whole.
- interrogate reviewers: three seats, run sequentially with
  isolated outputs (see Concurrency): (1) permissions — worker
  profile; family — default code family; effort — high target.
  (2) permissions — orchestrator profile; family — exception
  family, seated for the same named panel-diversity reason as the
  arena runners' second seat; effort — high target. (3) Astra 6.3
  seat (primo Codex, CLI slug `gpt-6-astra`, app slug
  `gpt-6.3-astra`); family — second vendor; effort — configured
  `medium` on the pin, against an xhigh role target, recorded as
  a difference. The two Claude seats are distinguished by family
  where family diversity is the intent — that is the diversity
  the panel actually provides. Every verified finding is
  adjudicated; the panel does not pick one winner's list.

## Seat rules

- **Verification seat.** Verification always runs on the
  `swarm workers` seat (worker profile, default family, high
  effort target), never on the seat that produced the work. The
  verifier's brief and output are separate from the producer's —
  a separate brief file and a separate output home are required,
  not optional.
- **Trivial mechanical seat — fallback ACTIVE, rose NO-ROUTE.**
  Upstream's default linkage is preserved: mechanical work reads
  the `swarm workers` line, unless this estate alias applies. The
  estate route would be a rose-served local model (primo, ports
  11434 censor / 11435 games). Checked firsthand 2026-12-28 by two
  lanes concurring (adapt and Astra review): both ports refuse
  connections and no rose process is listening, so the seat is
  NO-ROUTE and the fallback is ACTIVE now, not conditional. Until
  a re-check shows a live route, trivial mechanical work binds to
  the worker-profile Claude lane (narrow permissions, default
  family) at the lowest expressible effort. No effort level is
  expressible in the worker profile today, so the binding is: the
  worker profile, with the brief kept to the mechanical task and
  nothing more — the lowest-effort form the fleet can actually
  express. No cost ranking is claimed or implied: no cost
  comparison exists, and no profile encodes cost. Re-run `fleet-pstack-setup` step 1
  before relying on this seat. The eval playbook's
  dispatch/poll/packing-only worker is routed through this
  mechanical policy explicitly: it is trivial mechanical work,
  and upstream's medium-effort instruction for it is recorded as
  a target the current seat cannot express.
- **Hatch-side work.** A role may run as a Pax subagent on hatch
  instead of a primo lane when the work is hatch-local (citation
  checks, eval authoring, record work). The seat's three
  attributes carry over as targets, with the same expressibility
  gaps named.

## Budget

Upstream budgets move **reasoning effort**, and nothing else. The
ladder is `xhigh > high > medium > low`. Each role has a starting
effort (stated per role above, at `large`). `large` keeps the
starting level (moves 0 steps), `medium` lowers it one step,
`small` lowers it two steps — floored at `low`, capped at `xhigh`.
Panel entries are included: every seat in a panel list moves by
the same rule, and family is preserved at every budget. No role
runs above `xhigh`.

| Budget | Rule | What moves |
|---|---|---|
| large | starting level, 0 steps | nothing — the role lines as written |
| medium | starting level lowered 1 step | effort only; permissions and family unchanged |
| small | starting level lowered 2 steps | effort only; permissions and family unchanged |

**The fleet gap, stated in words.** No Claude profile in the fleet
expresses an effort level — both profile files carry no effort
setting — so a budget step currently changes the *target* effort
and nothing the profile enforces. Carrying effort in the fleet's
profiles is the fleet's named follow-on; until it lands, a budget
claim is a target statement, never a claim that the seat ran at
that effort. The Astra pin does carry effort (configured
`medium`), and a budget step for an Astra seat is a pin change,
not a profile change.

**Execution cap, not a budget.** `PAX_MAX_TURNS` (150 at the
standing default) may be retained only as an additional execution
cap — a limit on how long a lane may run, in the Claude arm of
pax-dispatch only (the Codex arm ignores it; both arms carry a
3600-second timeout). It is explicitly **not** a budget
equivalent: it does not move, express, or substitute for a
reasoning-effort level, and no budget line in this mapping is
stated in turns.

## Provenance

Adapted from the default table in upstream `setup-pstack` step 5
(pstack 0.15.51, MIT, cursor/plugins @
572c11662fb2a377c3704d21a73bd0ab1034459f) by lane grill-s0-adapt,
2026-12-28; mapping cured by lane grill-s0-cure, 2026-12-28, per
the second-vendor (Astra 6.3) review of record. The estate
checkout baseline the adaptation was staged from is cursor/plugins
@ 21fd23b108e61ccfbc99f48a07a3168dbec8e052, recorded separately;
the Astra review verified the route set byte-identical between
that baseline and current main at the pin above. Upstream's
defaults name commercial model slugs as history; no commercial
slug is a callable seat in this mapping, and none appears in an
operative line above.
