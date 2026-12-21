# Upstream provenance and adaptation notes

## Source

- Upstream: **mattpocock/skills**, skill `tdd`, path
  `skills/engineering/tdd/`, pinned commit
  `6634aff3416b6cd9cc6ac825ab68349096ff35eb`.
- Licence: **MIT**, © 2026 Matt Pocock (repo-root LICENSE; a copy is
  staged with the upstream artefact and carried in this bundle as
  `LICENSE`).
- Upstream artefact  (verbatim): the authoring machine
  `records/` (`SKILL.md`,
  `tests.md`, `mocking.md`, `agents/openai.yaml`, and the repo-root
  licence as `LICENSE.repo-root`). Review : the authoring machine
  `records/` — verdict ADAPT,
  whose three named adaptation terms this bundle implements.

## What this project skill is

An **adaptation**, not a copy: the upstream loop doctrine — behaviour
verified through public interfaces at pre-agreed seams, expected
values from an independent source of truth, mocking only at system
boundaries, vertical tracer-bullet slices instead of horizontal
slicing, red before green with no speculative features — restated in
project wording, with worked examples re-derived in
`references/test-examples.md` and `references/mocking-at-boundaries.md`.
The upstream `agents/openai.yaml` is vendor display metadata with no
project function and is not carried.

## Changes made in adaptation — each named

1. **The adversarial half added (project 50/50 split).** Upstream's
   tests are all behaviour-confirming; its anti-pattern list has no
   entry for the all-happy-path suite. The project version makes the
   split a rule of the loop (SKILL.md § The 50/50 split): half
   validation, half adversarial (malformed input, boundary abuse,
   forbidden states and orders), a validation test owes its
   adversarial counterpart before the work is done, and
   "all-happy-path" is named as a fifth anti-pattern.
2. **Refactoring scoped to a named post-green step.** Upstream states
   refactoring is "not part of the loop" and belongs to a review
   stage — an absolute line that, imported verbatim, would be quoted
   against the project's curative-fix rule. The project version scopes
   it (SKILL.md § Rules of the loop): never inside a red/green cycle;
   after green it runs as its own named step, on green, with tests
   re-run — neither a ban nor a deferral to an unspecified review.
3. **Seam confirmation recast as brief/design-record agreement.**
   Upstream confirms seams "with the user", presuming a synchronous
   human in the loop. The project version keeps the principle
   (pre-agreed, written down, no test at an unagreed seam) and changes
   the mechanic: seams are agreed in the task brief or the design
   record before the task runs, each with a one-line catches/misses
   note, and a task does not stop mid-cycle to renegotiate.
4. **Seam-vocabulary pointer repointed.** Upstream sends the reader to
   a sibling `codebase-design` skill by name. The project carries that
   vocabulary in its own codebase-design material, folded into
   `engineering-apply-workflows` (batch-3 record), and SKILL.md
   points there instead of at a name the project does not register.
5. **Completion criteria added.** Upstream is a pure reference with no
   done-state. The project version adds a Completion section (agreed
   seams covered, 50/50 split, no anti-pattern present, full suite
   green, post-green refactoring steps named) so a task's TDD work has
   a checkable end.

## Update path

The upstream pin above is the version . Re-intake on an
upstream move is a loop proposal (skill-improvement loop, update leg),
never a silent refresh.

## Correction — 2026-12-21

The published copy of this bundle carried a falsified upstream
attribution, introduced by the blanket name scrub applied at
publishing: the upstream author's first name was replaced
throughout, so the licence line read "Copyright (c) 2026 the
user Pocock" (LICENSE), "© 2026 the user Pocock" (this file),
and "the user Pocock's" (SKILL.md). All three now read "Matt
Pocock" / "Matt Pocock's", matching the upstream licence of
record. The upstream author is Matt Pocock (github.com/
mattpocock/skills); he is not the user of this skill.
Correction ruled by the Owner 2026-12-21 (Decision 19).
