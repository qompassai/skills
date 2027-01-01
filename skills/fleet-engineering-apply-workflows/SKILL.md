---
name: fleet-engineering-apply-workflows
description: >-
  Engineering method skills adapted from Matt Pocock's MIT-licensed
  skills set into estate idiom: the diagnosing-bugs feedback-loop
  discipline, TDD at pre-agreed seams, codebase-design vocabulary
  (module/interface/depth/seam), deepening by dependency category,
  design-it-twice interface comparison, two-axis code review
  (standards vs spec), and spec/ticket decomposition. Use when
  structuring engineering work in Lua or any estate language. Trigger
  keywords: diagnosing bugs, TDD, red-green, code review, to-spec,
  deep module, design it twice.
license: MIT
metadata:
  origin_lane: lua-skills-set-20261218
  domain: software-development
---

# Engineering workflows — Pocock's method, estate idiom

Provenance, stated plainly: these workflows are adapted from Matt
Pocock's `skills/engineering/` set (github.com/mattpocock/skills,
**MIT licence**, LICENSE file of record — the repo README carries no
licence section, so cite the LICENSE). The method transfers; his
repo-specific machinery does not. His set presumes his issue tracker,
triage labels, `GLOSSARY.md`/ADR layout, and Claude-Code Skill-tool
invocation. Here the same disciplines are recast in estate idiom:
the lane brief is the ticket, the gate numbers are the evidence, and
the Tiger Style review checklist is the standards axis. His
repo-setup and router skills (`setup-matt-pocock-skills`, `ask-matt`)
were **not** adapted — only their pattern (a one-time setup skill; a
router skill) is noted.

Fold, 2026-12-19 (Owner ruling; source review in the batch-3 intake
record): the two pieces of his `codebase-design` skill this adaptation
had not yet carried — `DEEPENING.md`'s dependency categories and seam
discipline, and `DESIGN-IT-TWICE.md`'s comparison method — are folded
into the sections below, in estate idiom. The vocabulary, the
deletion test, and the two-adapters rule were already here from the
original adaptation and are unchanged. His TypeScript examples and
`agents/openai.yaml` did not transfer, and his term "port" is not
carried — the estate words are seam and adapter. The full fold record
is in `references/provenance.md`.

## Diagnosing bugs — the feedback loop is the skill

This matches the estate's standing investigate-and-reproduce-first
rule; Pocock's version is the sharpest written form of it.

1. Build a tight, deterministic, fast, red-capable feedback loop
   first — a command that fails on the bug and passes without it.
   No loop, no phase 2. His ranking of loop constructions (failing
   test, headless reproducer, trace replay, …) is worth following in
   order before inventing a new one.
2. Minimise the reproducer until every remaining element is
   load-bearing.
3. State 3–5 ranked, **falsifiable** hypotheses before testing any
   of them; show them to the Owner when the work is his call.
4. Instrument one variable at a time. Tag every debug line
   `[DEBUG-xxxx]` so cleanup is a single search.
5. Fix the confirmed cause — curatively, never as a "known
   limitation" — then write the regression test at a **correct
   seam**. If no correct seam exists, that is itself an
   architecture finding; record it as one.

## TDD — behaviour at pre-agreed seams

- Test behaviour through public interfaces, one vertical slice per
  red-green cycle; refactoring belongs to the review step, not the
  loop.
- Seams are agreed **before** tests are written. In Lua work the
  seams are module boundaries: the exported table's functions, with
  host APIs (`vim.*`, `love.*`, process execution) behind the
  estate's explicit boundary functions so tests can substitute them.
- Named anti-patterns, refused on sight: implementation-coupled
  tests, tautological tests, mock drift (the double no longer
  matches the real interface), horizontal slicing (all tests first,
  all code after).
- Replace, don't layer: when a cluster of shallow modules is
  deepened, the tests move to the deepened module's interface — the
  interface is the test surface, and tests assert on observable
  outcomes through it, so they survive internal refactors. The old
  tests on the shallow modules are then deleted — but only after
  their replacements exist at the pre-agreed seam and pass against
  the confirmed behaviour. Deletion follows replacement, never
  precedes it; a refactor is not licence to delete tests ahead of
  their replacements.

For Lua specifically, the Tiger Style Lua guide §28 boundary set —
{0, 1, M−1, M, M+1} around every maximum, plus nil, false, malformed
input, cancellation, and cleanup-after-failure — is the test menu
each slice is chosen from.

## Codebase design — the vocabulary, used exactly

- **Module** (anything with an interface and an implementation),
  **Interface** (everything a caller must know), **Depth** (much
  behaviour behind a small interface), **Seam** (where behaviour can
  be substituted), **Adapter**, **Leverage**, **Locality**. Do not
  substitute "boundary" or "API" for these terms mid-discussion.
- The deletion test: if deleting a module makes the system simpler,
  it was not deep enough to keep.
- One adapter is a hypothetical seam; two adapters make a real one.
  Do not build the seam before the second adapter exists.
- In Lua this lands as: one module table per file, a small exported
  surface, host contact confined to the surface module (the same
  core/surface split the estate's Rust framework skills teach).
- Seams are internal as well as external. A deep module may carry
  internal seams — private to its implementation — that its own
  tests use. An internal seam is never promoted into the interface
  just because tests reach through it; what the interface exposes
  is what callers must know, nothing more.

### Deepening a cluster — classify the dependencies first

Before deepening a cluster of shallow modules, classify what it
depends on. The category decides both whether to deepen and how the
deepened module is tested across its seam:

- **In-process** — pure computation, in-memory state, no I/O.
  Always deepenable: merge the modules and test through the new
  interface directly. No adapter needed.
- **Local-substitutable** — a local stand-in exists: an in-memory
  filesystem, a throwaway database, the estate's boundary functions
  over host APIs. Deepenable when the stand-in exists; the deepened
  module is tested with the stand-in in the suite, and the seam
  stays internal — no adapter appears at the external interface.
- **Remote but owned** — the estate's own services across a process
  or network boundary (an MCP server, a primo service). The logic
  sits in one deep module; the transport is an adapter at the seam.
  Tests run an in-memory adapter; production runs the real
  transport.
- **True external** — third-party services the estate does not
  control. The dependency is injected at the seam and tests supply
  a mock adapter — with mock drift, named in the TDD section, as
  the standing hazard.

## Design it twice — competing interfaces, compared on the record

Ousterhout's rule: your first idea for an interface is unlikely to
be the best. When a deepening candidate's interface is genuinely
contested, do not settle it in one head:

1. Frame the problem space in a brief: the constraints any
   interface must satisfy, the dependencies and their categories
   (above), and a rough sketch that makes the constraints concrete
   — a sketch of the constraints, not a proposal.
2. Commission parallel lanes, each briefed independently with the
   vocabulary above and a different design constraint: minimise the
   interface (one to three entry points, maximum leverage per entry
   point); maximise flexibility; optimise for the most common
   caller, so the default case is trivial; and, where dependencies
   cross seams, design around the adapters. Each lane returns the
   interface (types, methods, invariants, ordering, error modes), a
   usage example, what the implementation hides behind the seam,
   the dependency strategy, and where its leverage is high and
   where thin.
3. Compare the returns on **depth** (leverage at the interface),
   **locality** (where change concentrates), and **seam
   placement**. Recommend one — opinionatedly, not as a menu — and
   say where a hybrid takes the best of two. The ruling is recorded
   like any other decision-walk ruling.

## Code review — two axes, never merged

- Review every diff on two independent axes, reported side by side
  and never cross-ranked: **Standards** (does it meet the house
  standard — for Lua, the Tiger Style Lua guide §29 checklist) and
  **Spec** (does it do what the brief/spec asked, no more, no less).
  A change can pass either axis and fail the other; both verdicts
  are reported.
- Surgical precision applies: every changed line traces to the
  request; pre-existing debt is flagged, not silently fixed.

## Decomposition — spec, then tickets

- `to-spec`: synthesise the current conversation into a spec
  without a fresh interview — the estate form is the lane brief
  written from the brief template, with verifiable success criteria.
- `to-tickets`: break the spec into tracer-bullet tickets, each
  declaring its blocking edges. The estate form is the lane split:
  self-contained briefs a lane can execute without inheriting the
  parent conversation.
- `wayfinder` (method only): work too big for one session becomes a
  shared map of decision tickets, resolved one at a time — the
  estate form is the decision walk: one ruling at a time, as
  tappable options, recorded as made.

## Companions

- `dev-lua-tiger-style-apply-tiger-style` — the standards axis for Lua review.
- `fleet-brainstorm-elicit-design`, `fleet-ethos-frame-task` — estate planning
  and intent-confirmation skills these workflows sit beside.

## Guardrails

- Preconditions: the work is engineering method — a bug to diagnose, a seam to test, a design or review to structure; the lane brief is the ticket and gate numbers are the evidence.
- Forbidden: diagnosing without a feedback loop (no fix from symptoms alone); tests written after the fact and presented as TDD; merging the two review axes (standards vs spec) into one verdict; importing the source set's repo-specific machinery (its tracker, labels, or Skill-tool invocation) into estate work.
- Stop conditions: no feedback loop can be built for a bug — name that as the finding and build the loop first; a seam was not pre-agreed — agree it before the test, not after the code.
- Owner-escalation acts: none by default; scope or doctrine changes the workflows surface are the Owner's rulings, recorded in the brief, not adopted silently.

## Outputs

- Artefacts: the workflow's product for the leg in play — a diagnosis with its feedback loop and confirmed cause, tests at the pre-agreed seams, a design-it-twice comparison on the record, a two-axis review (standards and spec reported separately), or a spec decomposed into tracer-bullet tickets with blocking edges.
- Homes: the calling lane's brief and record; tickets take the estate form — self-contained lane briefs with verifiable success criteria.
- Formats: the estate idiom of each workflow (Tiger Style review checklist as the standards axis; the decision walk for wayfinder-scale work).
- Verification: every claim cites its gate — the loop that reproduced the bug, the test that failed first, the gate numbers behind a review verdict.
- Failure output: the leg that could not be evidenced, named plainly — never a workflow reported as followed on intention alone.

