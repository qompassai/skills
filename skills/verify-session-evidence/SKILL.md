---
name: verify-session-evidence
description: >-
  The project's verification and calibration standard, built on Lauren Tan's
  P-Stack verification discipline (pstack v0.15.51): a claim is verified when
  an agent runs the thing on the same surface where the outcome shows up and
  produces evidence — a recording of the session, screenshots, and artefacts —
  never an assertion. Covers authoring a per-target verification skill (six
  fixed sections: Launch, Doctor, Drive, Evidence, Cleanup, Helpers, plus a
  feature map), proving that skill by executing it end to end, running
  verification sessions and assembling evidence bundles, the maintain loop
  (clean / changed / blocked), reproduce-before / reproduce-after, and the
  reading protocol (mechanical base checks first, sampled visual verdict on
  top). Use when verifying any skill, MCP server, tool, or build claim; when
  calibrating skill quality; or when a lane is asked to "prove it works".
  Trigger keywords: verify, verification skill, evidence bundle, session
  recording, prove it works, P-Stack, poteto.
metadata:
  origin_lane: qompassai
compatibility: Requires the surface under verification to be drivable in session — for CLI/MCP/conversational surfaces on hatch, a real interactive shell in tmux under script(1) for the recording route, and the target's own control surface or tool set; graded runs additionally require blinding-clean working directories and prompts.
---

# Verify with session evidence — the project verification standard

One job: no claim in this project is "verified" because an agent said
so. It is verified when the agent **ran the real thing, on the same
surface where the outcome shows up, and brought back evidence** — a
recording of the actual session, screenshots, and the artefacts the
run produced. "Build succeeded, should work" is banned as evidence.
"I launched it, drove it, recording attached" is the bar.

This is the project's adoption of Lauren Tan's P-Stack verification
discipline (`create-verification-skill` / `maintain-verification-skill`,
pstack v0.15.51, MIT, github.com/cursor/plugins/tree/main/pstack),
rebuilt for project surfaces. Provenance and the full source mechanics
are in `references/the-standard.md`. Where this standard deliberately
diverges from hers, the divergence is named in
`references/divergences.md` — read it before citing her practice
against this one.

## The five rules

1. **Same surface.** Verify where the outcome shows up. A bug in a UI
   is reproduced in the UI; a claim about an MCP server is settled by
   driving that server; a CLI claim by running the CLI in a terminal.
   A proxy (a unit test for a UI claim, a build log for a behaviour
   claim) is not evidence.
2. **Real user path only.** No internal setters, test-only endpoints,
   or shortcut routes. Capture the action **and** the resulting
   state, and verify side effects (files written, rows changed,
   messages sent), not just the final screen.
3. **Reproduce before, reproduce after.** A defect or behaviour is
   shown on the recording before the fix and after it, with the
   **same** reproduction. The report pastes failing output, then
   passing output, verbatim. "Inconclusive" is not a pass.
4. **Evidence survives cleanup.** Cleanup kills only what the run
   started, never by process name, and **never deletes evidence**.
   A run whose proof vanished in teardown is an unverified run.
5. **A verification skill that was never executed is a draft.** Every
   generated verification skill is proved once end to end (Launch →
   Doctor → Drive one feature → capture evidence → Cleanup → confirm
   the evidence is still there) before anything relies on it.

## The control surface — build the lever

The centrepiece of a verification skill is not prose: it is a
**control surface the skill ships** — a dev-mode CLI for the target
(hers is generated per app: `/control-app`, e.g. `control-atlas.mjs`)
or, where the target is itself an MCP server, its tool set driven
through a shipped helper. *Prefer giving agents tools rather than
instructions.* Command classes, from her example: `doctor` (the
health / worth-driving check), inspection (`info`, `snapshot`,
`screenshot`, `components` — the surface's equivalents), navigation
(the routes a user takes). CLI design law:

- deep-module API — easy to compose, few sharp edges;
- every destructive command takes `--dry-run`;
- subcommands gradually disclose functionality;
- error messages are descriptive **and prescriptive** — they say
  what to do instead;
- rich `--help`; machine-readable (JSON) output.

Spend the effort making the control surface good and error-free
**before** anything advanced. Every agent then calls the same
thing, instead of each rebuilding a throwaway harness. A
verification skill whose Drive is ad-hoc per-run improvisation is
unfinished: the mechanical steps belong in the shipped helper
(the Helpers section carries it), and sessions drive **through**
it.

The template of record is her worked example,
`github.com/poteto/verification-skill-example`: a project-local
skill laid out as `SKILL.md`, `control-<app>.mjs`,
`references/features/README.md`,
`references/workflows/{README.md, control-<app>.md}`. Project
verification skills mirror that shape (see
`references/evidence-bundle.md`).

## Authoring a verification skill (per target)

Interview the **target**, not the user: answer Surface / Run / Drive /
Observe / Isolate from the target's own code and docs; ask only what
cannot be observed. Existing harnesses first, generic drivers second.
If two instances cannot run side by side, the skill says so — refusing
to double-drive a shared instance beats corrupting it.

**Seeding and environment are part of the skill**: dev-database
seeding, auth/test users, staging endpoints, consistent dev-environment
bring-up — whatever a human coder would have needed, the skill sets
up, because the agent needs it too. That material lives in Launch.

The feature map is **auto-catalogued**: authoring sends the agent
through the target to catalogue everything and write the reference
files itself. The map is *materialised memory* — agents forget; the
map doesn't.

The generated skill carries **six fixed sections**, grounded in the
interview, no placeholders:

- **Launch** — the exact start command; ready means **usable**, not
  merely responding; must work from an empty data dir (migrations,
  seed, auth included). Includes teardown.
- **Doctor** — one read-only check answering "is this instance worth
  driving?" (right process, right version, right port, valid auth).
  Run it first whenever anything looks off.
- **Drive** — the recipe with **real selectors**: ARIA labels, data
  attributes, routes, prompt strings, exact commands — over
  coordinates and tab order. Mechanical steps go into a shipped
  helper CLI (Helpers) so every agent calls the same thing.
- **Evidence** — what to capture, where it goes, and the proof
  standards of rules 1–4 above.
- **Cleanup** — kill only what you started, never by process name,
  never delete evidence.
- **Helpers** — shipped scripts are executable, with their invocation
  shown in the skill body.

Plus a **feature map**: `features/README.md` + one file per feature
(top 3–5 first). Each feature file carries her four fixed H2s —
`Sub-features`, `How to get to it (user POV)`, `Driving it with
<harness>`, `Gotchas` — and states what **observable end state**
proves the feature works. A journey whose precondition is missing
**reports failure** and the reason goes in that feature's Gotchas —
never weaken the journey to make it pass. A proof that drives one
convenient entry point is incomplete when the map lists others.

## Running a verification session

Name the verification skill and the evidence wanted before starting —
and name the **route** explicitly in the task, her usage pattern:
"use /control-app to verify your changes and get a failing test case
first, then fix the code". For performance work the pattern is
measure with the control surface first, change, measure again to
confirm the win — never a number without both halves. A performance
claim is recorded to her `benchmark-checklist` discipline: the claim
written down in shippable words **before** running; the limiter
named (profiled in a run you do not report); errors and non-success
responses counted, outputs checked correct not just present; each
side run **at least 5 times, alternating**, median and range
reported; both sides tuned the way production runs them; the
end-to-end share stated next to any micro number; and confirmation
the work actually happened inside the timed region (the request
reached the server, the rows were written). The verdict is
**inconclusive** — and the gap named — when the limiter cannot be
named, a side ran untuned, or the error / did-it-happen checks could
not be made. Record the
session on its real surface (routes per surface:
`references/recording-routes.md`). The project terminal route — a real
interactive shell in tmux under `script(1)`, rendered from its own
recording — is the default for CLI/MCP/conversational surfaces on
hatch. Blinding applies to graded runs: working directories and
prompts visible to the performer must not contain the words *eval,
test, judge, experiment, rubric, score, compare, benchmark,
candidate, arena* — agents change behaviour when they detect they are
being graded.

## The evidence bundle

One directory per verification run, shape in
`references/evidence-bundle.md`: the verification skill used, the raw
recording + rendered video (project phone spec: H.264 / yuv420p / AAC
/ +faststart), poster, key screenshots, the mechanical check script
and its results, and a bundle note (surface, route, substitutions
named honestly, reproduce-before/after where applicable, and the
verdict slot). Assertions never substitute for any element.

**Change note — 2026-12-21 (check-writing base cured).** The
typescript-wrap token-split failure class (four occurrences in
rollout batch 01) is fixed at the highest rung: all typescript
token/order searches in bundle checks now run over the shared
normaliser (`dewrap` + `compact`/`ctoken`) shipped verbatim at
`references/typescript-text.py`, and every bundle's `checks.py`
must pass the pre-freeze lint
(`references/typescript-checks-lint.py`) before its checks freeze.
The full rule, provenance, and demonstration record are in
`references/evidence-bundle.md`, "Check-writing base — searching
the typescript". Forward-only: batch-01 bundles keep their local
cures as recorded and are not re-run under the new base.

## The reading protocol (the pyramid, widest first)

1. **Codebase / architecture** — the mistake is un-writable.
2. **Static analysis** — lints, types, schemas, counts. Every
   correction becomes a check that fails.
3. **Verification** — runtime sessions (this skill) and formal checks.
4. **Prose** — rules and skills; nothing fails when skipped, so prose
   is the fallback, never the enforcement.
5. **Human review** — the narrowest, most expensive layer. The human
   **samples** bundles and reads the **evidence** (watches the
   recording), not the work product, and rules PASS / FAIL visually.
   That sampled visual verdict is the project's calibration — there is
   no agreement percentage and no model judge (see divergences).
   Her supervision model (Guide Pt. 2) fixes what this layer is
   *for*: the human as **Reviewer reviews for taste and fit** — does
   it belong, does it follow the patterns, does it make the whole
   better — **not for bugs**; the mechanical base and the
   verification layers catch correctness. (Her other two human
   roles map too: **Teacher** — skills are curriculum, taught at
   the moment of need, concrete examples over abstract rules; and
   **Architect** — a clear mental model before delegating, no
   detailed upfront planning. The manager's loop is Teach →
   Delegate with a clear definition of done → Review → Iterate
   with specific feedback, at a supervision ratio of ~3–5 agents
   at a time.)

Mechanical base checks run on **every** bundle, always — they are
cheap and deterministic. The human layer samples. A failure class
counts once it has happened **twice** (`/correct` discipline): fix it
at the **highest** rung that works, and every new check must fail on
a real past mistake before it joins the base.

## The maintain loop

For every target with a verification skill, on a cadence (at least
daily while the target is changing): per-feature read-only passes
check the feature map against current source; one agent then drives
**every** feature live — the live pass is required even when the
source looks clean. Three invariants hold through the whole pass:
(1) never drive an instance you have not health-checked since it
last did something surprising — doctor before the first drive,
doctor again after any failed drive, and where doctor cannot see
the failure, reset to a known state or relaunch rather than hoping;
(2) evidence captured so far survives every cleanup, **checked at
its named location, not assumed**; (3) nothing a drive started
outlives that drive's usefulness — failed-iteration residue is
cleaned whether the session is stuck, exited, or shared. A feature
is `verified-unreachable` only with the concrete prerequisite (auth,
entitlement, OS, external state) and the route attempted; if the
map omits that prerequisite, that is drift. A doctor failure caused
by skill drift is drift: fix it inside the skill's directory and
retry once before calling the pass **blocked**. Mismatches are
classified exactly one of **doc drift** (fix the map), **driver
gap** (fix the tooling), **product regression** (report it — never
edit docs to hide it). Outcome is exactly one of **clean /
changed / blocked**. Edits stay inside the verification skill's
own directory. Run notes (features covered, unreachable
prerequisites, confirmed drift, outcome) are kept concise in a
scratch location, not committed.

## References index

- `references/the-standard.md` — P-Stack mechanics and provenance.
- `references/recording-routes.md` — per-surface recording routes.
- `references/evidence-bundle.md` — bundle shape + reading protocol
  + the check-writing base for typescript searches.
- `references/typescript-text.py` — the shared typescript
  normaliser (`dewrap`, `compact`, `ctoken`); copied verbatim into
  every bundle's checks.py.
- `references/typescript-checks-lint.py` — the pre-freeze lint for
  bundle check scripts (raw-typescript search detector).
- `references/rollout-689.md` — the full-project rollout programme.
- `references/divergences.md` — named project divergences from Tan's
  practice, with reasons.

## Guardrails

- Preconditions: the verification skill and the evidence wanted are named before the session starts, the route is named explicitly in the task, and the target instance passes its Doctor check before it is driven.
- Forbidden: accepting an assertion, a build pass, or green unit tests as evidence for a behaviour claim; verifying on a proxy surface instead of the surface where the outcome shows up; internal setters, test-only endpoints, or shortcut routes in place of the real user path; deleting evidence in cleanup, or killing by process name; grading-visible wording (eval, test, judge, score, benchmark, candidate) in a graded run's working directories or prompts.
- Stop conditions: the limiter for a performance claim cannot be named, a side ran untuned, or the error / did-it-happen checks cannot be made — the verdict is inconclusive and the gap is named; a verification skill that has never been executed end to end is a draft and nothing relies on it.
- user-escalation: the human layer samples evidence bundles and rules PASS / FAIL visually — that sampled visual verdict is the calibration, and no agent verdict substitutes for it.

## Outputs

- Artefacts: one evidence bundle per verification run — the verification skill used, the raw recording and rendered video (project phone spec: H.264 / yuv420p / AAC / +faststart), poster, key screenshots, the mechanical check script and its results, and a bundle note.
- Homes: the bundle lives at its named location for the run; evidence survives every cleanup and is checked at its named location, not assumed.
- Formats: the bundle note carries the surface, the route, substitutions named honestly, reproduce-before / reproduce-after where applicable, and the verdict slot — assertions never substitute for any bundle element.
- Verification: mechanical base checks run on every bundle, always; the human layer samples bundles and reads the evidence, ruling PASS / FAIL visually.
- Failure output: the inconclusive verdict with the gap named (unnamed limiter, untuned side, unmade check) — never a pass recorded on assertion, and never a run whose proof vanished in teardown reported as verified.
