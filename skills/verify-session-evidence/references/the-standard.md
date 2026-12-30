# The standard — P-Stack verification mechanics and provenance

Source of record: deep-research report, hatch
`~/workspace/research_notes/lauren-tan-pstack-verification-process-20261221-1427/report.md`
(2026-12-21), built from the pstack repository itself
(github.com/cursor/plugins/tree/main/pstack, **v0.15.51**, 2026-12-04;
60 SKILL.md = 36 task + 24 principle; 22 playbooks; 2 subagents; MIT)
and the full transcript of Lauren Tan's Maven/Lenny session.
`control-ui` / `control-cli` live in **cursor-team-kit**, not in
pstack — do not attribute them to the bundle.

Guide provenance (X Articles, read in full 2026-12-21): Pt. 1
"Verification is all you need",
`x.com/poteto/status/2094457600259842065` (2026-08-31) — the
verification method and the control CLI. Pt. 2 "The art of
supervising someone smarter than you",
`x.com/poteto/status/2097732320606507506` (2026-09-09) — the
supervision model. Predecessor post: "Loops You Can Trust",
`x.com/poteto/status/2069824386283319343`. Worked example of
record: `github.com/poteto/verification-skill-example`.

## The control CLI — "Build the lever"

The centrepiece of the method (Guide Pt. 1): the verification
skill ships a **dev-mode control CLI** for the target — hers is
literally named `/control-app`, generated per app
(`control-atlas.mjs`). Verbatim command classes from her example:
`doctor` (the health / worth-driving check); inspection (`info`,
`snapshot`, `screenshot`, `components`); navigation (`home`,
`new-session`, …). CLI design law:

- deep-module API — easy to compose;
- any destructive command takes `--dry-run`;
- subcommands gradually disclose functionality;
- error messages descriptive **and prescriptive** — they say what
  to do instead;
- rich `--help`; machine-readable (JSON) output.

"Prefer giving agents tools rather than instructions." The effort
goes into making the CLI good and error-free **before** anything
advanced: every agent then calls the same lever instead of
improvising a harness per run. In the six-section skill (below),
the CLI *is* the Helpers section made real, and Drive is written
against its commands. Her worked example's file shape —
`.cursor/skills/verify-atlas/` = `SKILL.md`, `control-atlas.mjs`,
`references/features/README.md`,
`references/workflows/{README.md, control-atlas.md}` — is the
template project verification bundles mirror (see
`evidence-bundle.md`).

## Why verification is the core

Tan's origin: fixing lag by hand, she was "the meat proxy" between
her agent and Chrome DevTools — screenshotting traces, relaying them,
getting confident wrong answers. No verification skill ⇒ the human
is the bottleneck and cannot parallelise. Her definition: the agent
must be able to run the application "however your application is
exposed to your users… run it for real, and actually test and verify
its own work. It doesn't guarantee your agent writes good code, but
it allows them to at least write correct code." Verification answers
*is it correct*; the rest of the process answers *is it good*.

## create-verification-skill — the five steps

1. **Interview the repo, not the user.** Surface / Run / Drive /
   Observe / Isolate, answered from the codebase; ask only what
   cannot be observed. Drive: existing harnesses first (Playwright /
   Cypress specs, expect scripts, PTY helpers, curl-able endpoints,
   a debug port), then generic recipes — browser/CDP for web &
   Electron, tmux/PTY for CLI/TUI, plain HTTP for services. If the
   checkout doesn't build or start as-is, fix that first or report
   precisely.
2. **Generate the skill** — six fixed sections: **Launch** (exact
   command; ready = *usable*, not just responding; works from an
   empty data dir; teardown included), **Doctor** (one read-only
   "is this instance worth driving?" check), **Drive** (real
   selectors — ARIA labels, data attributes, prompt strings, routes
   — over coordinates/tab order), **Evidence**, **Cleanup** (kill
   only what you started, never by process name; **cleanup never
   deletes the evidence**), **Helpers** (scripts executable,
   invocation shown). Design rule: split judgment from mechanics and
   move the mechanical parts into a CLI the skill ships — before
   that, every agent rebuilt a throwaway harness, some broken, all
   discarded. The CLI is glue around the driver (Playwright/CDP
   class); its value is that every agent calls the same thing.
3. **Seed the feature map** — `features/README.md` + one file per
   feature (top 3–5 first). Per feature: what it is, how a user
   reaches it, how to drive it, what observable end state proves it
   works, Gotchas. If seed data lacks a precondition a journey
   needs, the journey **reports a failure** and the reason goes in
   Gotchas — never weaken the journey to make it pass.
4. **Prove the generated skill** — run Launch → Doctor → Drive one
   feature → capture evidence → Cleanup, then confirm the evidence
   **survived** cleanup. "A generated skill that was never executed
   is a draft, not a deliverable." If proved in a stand-in, list
   every step the stand-in did that the target won't — those stay
   unverified until a run on the real target.
5. **Offer the maintenance loop** (below); cadence at least daily in
   her practice, ideally a scheduled automation.

**Seeding and environment are part of the skill.** Dev-database
seeding, auth/test users, test/staging endpoints, consistent
dev-environment bring-up — everything a human coder would have
needed, the skill provides, because the agent needs it too. In
the six sections this material lives in Launch (and the control
CLI's setup commands).

**Feature maps are auto-catalogued.** `/create-verification-skill`
sends the agent through the app to catalogue everything and write
the reference files itself. The map is *materialised memory* —
agents forget; the map doesn't.

## maintain-verification-skill — the loop

Per-feature read-only subagents check the map against current
source; one agent then drives **every** feature live in one session
(source that looks fine still gets a live run). Every mismatch is
classified exactly one of: **doc drift** (fix the map), **driver
gap** (fix the tooling/scripts), **product regression** (report it;
never edit docs to hide it). Edits only inside the verification
skill's own directory. Terminal outcome exactly one of **clean** /
**changed** (at most one PR of proven corrections) / **blocked**.

## Evidence rules (verbatim discipline)

- Real user path only; no internal setters or test-only endpoints.
- Capture the action **and** the resulting state — one convincing
  final screenshot is not proof.
- Verify side effects (files, DB rows, messages) alongside the
  visible.
- Mocks only where a production boundary already isolates the
  external system.
- Don't trust a dry-run's name; observe what it actually skips.
- Reproduce on main first; fix; re-run the **same** repro; the
  report pastes failing output then passing output verbatim.
  "Inconclusive" is not a pass.
- Same-surface rule: verify on the surface where the problem showed
  up. Tests alone are not sufficient verification.
- Banned as evidence: "build succeeded, should work", "it compiles",
  a guard added "just in case", the writing agent's own claim of
  done. Every claim in a report either carries its evidence or is
  tagged measured / inferred / guessed.

Video is not a separate product in her stack: Playwright
`recordVideo`, cloud-session recordings, and a 30–60 s review clip
attached to the work item are the forms. The project's recording
routes (`recording-routes.md`) are the local equivalents.

## The verify-atlas proof bar (worked example, verbatim discipline)

Her worked example's Proof bar adds recording requirements the
six-section summary alone does not carry:

- "Do not submit 'look, it opens' captures." A proof exercises the
  production user path and shows the observable result a skeptical
  reviewer would accept.
- Run `doctor` first — **a video against a stale bundle is not
  evidence**.
- Read the feature file; exercise **every reachable entry point**,
  and the success / cancel / error / empty / persistence paths
  the change can affect. For broad sweeps, walk the feature map
  top to bottom.
- **Show the trigger and the stable end state in the same
  recording.**
- Verify side effects, not just pixels: DOM attributes, clipboard,
  network/RPC log, file contents, or a reload / switch-away
  round trip.
- Wait on observable end states (`wait-settle`), not fixed sleeps.

## benchmark-checklist — the recording spec for numbers

Any performance number is vetted before it is reported: the claim
written in shippable words before running; the limiter named
(profiled in an unreported run); errors counted and outputs
checked correct, not just present; each side run ≥5 times,
alternating, median + range; both sides tuned as production runs
them; the micro result stated as a share of the end-to-end path;
and "did it even happen?" — the work confirmed inside the timed
region. Verdict **inconclusive** (gap named) when the limiter is
unnamed, a side ran untuned, or the error / did-it-happen checks
could not be made. The project's SKILL.md carries this as the
recording requirement for perf journeys.

## show-me-your-work — the decision trail

For long-running or unattended work she keeps one canonical log:
a TSV, one row per decision — `ts / phase / decision / why /
evidence / result` — evidence a **pointer** (commit SHA, PR,
`file:line`, artefact path), never prose; result a predicate
state (`tests green`, `reverted`, `INCONCLUSIVE`, `open`).
Append-only: a wrong call gets a superseding row, never an edit.
Before handback the log is **audited against the transcript**
(every row maps to a real decision; every evidence pointer
resolves and shows what the row claims; unlogged forks are gaps
to add), and a **cross-model review** of the trail (a subagent on
another vendor's model) flags weak evidence, skipped verification,
and risky choices in an "Attention" section. Project bundles carry
the TSV for multi-phase or unattended runs (see
`evidence-bundle.md`); the transcript audit applies to rollout
batches.

## Her eval playbook — preregistration and adherence

Beyond blinding (below): variants, tasks, grading checks,
exclusion rule, and promote threshold are **frozen before
running**; deterministic checks are defined first and held back
from candidates; stochastic cells run `k ≥ 2` trials and gaps
inside noise are inconclusive; manipulation adherence and zero
contamination are **verified from the candidates' transcripts,
not self-report**; dropouts are reported intention-to-treat
before any per-protocol slice; and the operator **reads every
candidate output end to end** before synthesising.

## Her eval playbook (the calibration mechanics this project adopts)

- An eval is "a unit test for an agent [skill]" — no special
  framework; run one every time a skill changes.
- **Blinding is the core rule:** candidate working directories and
  prompts must not contain the words **eval, test, judge,
  experiment, rubric, score, compare, benchmark, candidate, arena**
  — agents can tell, and change behaviour when they do.
- The judge is a **different model family** from the candidate and
  sees only anonymised labels + the rubric (models favour their own
  family's outputs). See `divergences.md` for the project's ruling at
  this layer.
- Hill-climb under `/loop` "until everything is 10 out of 10";
  skills are graded on outcome **and** token efficiency.

## The potato pyramid (inverted — widest first)

1. **Codebase** — architecture/API design; make the mistake
   un-writable; delete old ways agents would copy.
2. **Static analysis** — lints, types, compilers, tests, CI; every
   correction becomes a check that *fails*.
3. **Verification** — runtime (run it, prove it) + formal.
4. **Prose** — rules, skills, AGENTS.md. Nothing fails when an
   agent skips them; weakest enforceable layer.
5. **Human review** — narrowest, most expensive; judgment and
   review of **evidence**, not diffs. She samples landed work,
   looks for bad patterns, and fixes the *environment* that
   produced them.

`/correct` operationalises moving rules down: a mistake class
counts after **2 occurrences**; fix at the **highest rung** that
works (architecture → types → lint/CI, whose error must name the
fix → tests → docs last, only for judgment calls); every new check
must **fail on a real past mistake** before it is adopted.

## Usage patterns

- **Name the route in the task**: "use /control-app to verify
  your changes and get a failing test case first, then fix the
  code." The verification skill is invoked explicitly, not hoped
  for.
- **Performance**: measure with the control CLI first, change,
  measure again to confirm the win.
- **/swarm**: fan out parallel agents on the same task, merge the
  best result.
- **Automations**: once a verification skill is trusted, routines
  pipe user reports (Slack etc.) into automatic reproduction and
  bug filing.

## Supervision (Guide Pt. 2) — what the human layer is for

"The art of supervising someone smarter than you" (2026-09-09).
The human's roles: **Teacher** (skills are curriculum, taught at
the moment of need; concrete examples over abstract rules),
**Reviewer** (reviews for **taste and fit** — does it belong,
does it follow the patterns, does it make the codebase better —
**not for bugs**; the verification skill catches bugs),
**Architect** (a clear mental model before delegating; no
detailed upfront planning). The manager's loop: Teach → Delegate
(with a clear definition of done) → Review → Iterate with
specific feedback. Her supervision ratio: **3–5 agents at a
time**.

Project mapping: the user's sampled visual verdicts are the
Reviewer role — fit and quality judged on evidence — while the
mechanical base and the verification layers carry correctness.

## The trust curve (ordering)

One agent, you as verifier → verification skill + feature map →
skills encoding failure modes → evals for the skills → strict
codebase → cloud agents → auto-merge with review-on-main. "You
can't spawn 100 agents when you don't even trust the output of
one." Automation comes last: wiring reports into an unverified
loop mass-produces sloppy output.
