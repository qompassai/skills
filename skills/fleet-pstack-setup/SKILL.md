---
name: fleet-pstack-setup
description: "Configure which fleet seats the p-stack route skills use per role and at what effort budget, by writing the estate role-to-model mapping. Use when asked to set up p-stack, configure p-stack models or seats, change the p-stack budget, or re-map a p-stack role. Not for running a workflow itself; that is fleet-pstack-mode. Not for writing any ~/.cursor file; the estate mapping is a references artefact, never a Cursor rule."
license: MIT
compatibility: Requires the canonical skill tree on hatch and primo access via primo-ssh for seat verification; no Cursor installation is used or written.
allowed-tools: Read Grep Glob Write Edit Bash
metadata:
  origin_lane: grill-s0-adapt
  content_label: sfw
---

# Set up the p-stack route set for the fleet

Upstream, setup-pstack detects the models a Cursor session can call and
writes `~/.cursor/rules/pstack-models.mdc`. The estate has no Cursor
seats. This adaptation keeps the job — one governed place where every
p-stack role's seat and budget is decided — and changes the artefact:
the mapping is `references/pstack-models-fleet.md` in this skill, and
the seats are fleet seats (pax-dispatch Claude lanes on primo, Astra
6.3 for second-vendor seats, a Claude verification lane, and a local
rose-served model only where a live route is verified).

## Steps

1. **Verify the seats firsthand.** A seat is real only when it was
   observed: pax-dispatch profiles on primo (`orchestrator`, `worker`)
   — including what each profile actually carries (permissions,
   family, and whether it expresses any effort level) and
   pax-dispatch's concurrency behaviour (it serializes workers under
   one focus) — the Astra 6.3 CLI route, and — for the trivial
   mechanical seat — a live rose endpoint answering on primo
   (11434 censor / 11435 games).
   A route that does not answer is recorded NO-ROUTE in the mapping;
   never write a seat you have not confirmed exists.
2. **Load current state.** Read `references/pstack-models-fleet.md`.
   Values already there are the current choices unless the Owner
   changes them. Retired roles (any role not in the mapping's role
   list) are dropped and the drop is reported.
3. **Budget, map, and confirm.** Ask for a budget with three options:
   `large`, `medium`, `small`. A budget moves reasoning effort only,
   on the ladder `xhigh > high > medium > low`: each role's starting
   level moves 0 steps at `large`, 1 step down at `medium`, 2 steps
   down at `small`, floored at `low` and capped at `xhigh`, panel
   entries included, family preserved. State each role's seat as
   three separate attributes — permission breadth (profile), model
   family, reasoning effort — never letting one stand in for
   another. Where a profile cannot express an effort level, the
   mapping says so in words; that gap is named, not claimed.
   `PAX_MAX_TURNS` is an execution cap only, never a budget
   equivalent, and is never stated as one. Show every role with its
   seat, marking any seat that failed step 1 as needing a choice,
   and confirm before writing.
4. **Validate.** Every seat named must have passed step 1 in this
   session or carry a NO-ROUTE mark with its fallback. The cross-judge
   rule is vendor exclusion, as upstream requires: the judge is never
   the parent's vendor, and an unavailable eligible seat means the
   judging step is skipped with disclosure — never a same-vendor
   fallback.
5. **Write the mapping.** Rewrite `references/pstack-models-fleet.md`
   whole, so re-runs stay idempotent. Never write `~/.cursor/` on any
   machine.
6. **Confirm.** Tell the user the mapping was written and that it
   applies to new lanes. Re-running this skill updates it.
7. **Offer verification skills (once each, no pushing).** If the
   target project has no way to drive the real app for proof, offer a
   verification skill via `fleet-skills-generate-verification`. If it
   has no formal verification skill, offer one via
   `fleet-skills-generate-formal-verification`. On no, move on.

## Trigger-scoped loading

This skill loads only when its trigger fires (setup, seat mapping, or
budget change). The route skills read the mapping artefact at their
own trigger time; the mapping is data, not an always-applied rule.

## Guardrails

- Preconditions: the mapping file has been read (or its absence confirmed) and each candidate seat verified firsthand on primo in this session.
- Forbidden: writing any `~/.cursor/` file; naming a commercial model slug as a callable seat (upstream slugs may appear only in provenance, labelled as upstream history); inventing a seat, profile, or route that was not observed.
- Stop conditions: a seat the Owner chose cannot be verified and has no NO-ROUTE fallback recorded; the Owner has not confirmed the table in step 3.
- Owner-escalation acts: pushes, merges, deploys, deletions, messages to
  people outside the run, and any spend stay the Owner's acts or need
  the Owner's named authorization; this skill never grants them itself.

## Outputs

- Artefacts: the updated `references/pstack-models-fleet.md` and a short in-chat confirmation naming changed roles and dropped retired roles.
- Homes: this skill's `references/` in the canonical tree (hatch `~/workspace/custom-skills/fleet-pstack-setup/`); the published copy reaches primo only through the registry landing route.
- Verification: a mechanical slug sweep over the mapping finds no commercial slug in an operative line, and every seat line names a seat verified in step 1 or a NO-ROUTE mark.
- Failure output: no mapping is written; the report names the unverified seat and the missing confirmation or route.

## Provenance

Adapted from Lauren Tan's pstack `setup-pstack` (pstack 0.15.51,
MIT), cursor/plugins @ 572c1166, in estate shape by lane
grill-s0-adapt; mapping cured by lane grill-s0-cure. Full basis and estate changes:
`references/provenance-and-basis.md`. Where this skill and the
upstream text differ, this skill governs in the estate.
