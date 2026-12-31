---
name: dev-gdscript-tdd-drive-development
description: >-
  Drive GDScript and Godot 4 development test-first, in GUT idiom:
  a failing GUT test or test scene is written before the script or
  scene that makes it pass, the RED failure is observed in a
  headless GUT run, the production change is the minimum that turns
  it green, and refactoring happens only under a green suite.
  Adapts the estate TDD loop (dev-tdd-run) to Godot: GutTest unit
  tests, instanced scene tests as tracer bullets, signal-based
  assertions, and the half-validation / half-adversarial split.
  Use when implementing, bug-fixing, or refactoring GDScript and
  the work should be led by tests. Trigger keywords: TDD Godot,
  red-green-refactor, failing test first, GUT test-first, tracer
  bullet, regression test scene.
license: MIT
compatibility: >
  Requires Godot 4 (the project's pinned editor version) with headless mode available, the GUT addon vendored at addons/gut in the project, and the GDScript Tiger Style pair applied to every script produced or reviewed. All gate runs are headless and bounded with timeout; the editor is never the verification route.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# GDScript TDD — the loop in GUT idiom

One job: no GDScript in this estate lands ahead of the GUT test
that specifies it. The loop is the estate's — `dev-tdd-run` is the
parent method and governs where this skill is silent — restated in
Godot's tools: the failing test is a `GutTest` script or a test
scene, RED is observed in a bounded headless GUT run, GREEN is the
minimum script or scene change, and refactoring happens only
under green. Test idiom in depth: `dev-gdscript-testing-write-tests`.
Code standard: `dev-gdscript-tiger-style-apply-tiger-style` and
`dev-gdscript-godot-apply-tiger-style`.

## The cycle

1. **RED — one failing test, failing for the right reason.** Write
   a single test naming the next behaviour: one contract increment
   (one input class, one state transition, one signal). For logic,
   a `GutTest` unit test; for composed behaviour, a scene test
   that instances the real scene with `add_child_autofree()` and
   drives its public surface. Run it headlessly (Gate) and read
   the failure: a parse error naming the missing script or method,
   or an assertion failure on the behaviour itself. A test that
   fails because the harness, the scene path, or an autoload is
   broken is not a RED — fix the test first. A test that passes
   immediately proves nothing; strengthen it until it can fail.
2. **GREEN — the minimum production change.** Write only the
   GDScript or scene change that turns that test green. No
   speculative exports, no neighbouring cleanup, no second
   behaviour. Hard-coding a return to pass is a smell that the
   test is too weak: add the boundary case, do not generalise
   blind.
3. **REFACTOR — cleanup under green.** With the whole GUT suite
   passing, remove duplication, name the bounds as constants,
   apply Tiger Style. Re-run the suite after each step; a red
   suite during refactor means the step changed behaviour —
   revert the step, not the test.
4. **Repeat at the next behaviour.** One cycle per increment,
   vertical slices — one test, one implementation, repeat; never
   all the tests first (horizontal slicing locks in imagined
   behaviour). A bug fix starts the same way: investigate and
   reproduce first, and the reproduction — a test or test scene
   that fails exactly as the bug report describes — IS the RED.
   Only the confirmed cause informs the fix.

## Seams and the split

- **Seams are agreed before the cycle starts** and written in the
  brief or design record: the public surface the test observes
  (a script's methods and return values, a scene's signals and
  exported properties), with what a test there catches and misses.
  No test is written at an unagreed seam, and a lane does not
  renegotiate a seam mid-cycle.
- **Tests verify behaviour through the seam**, never internals:
  no asserting on private variables, node-internal call order, or
  a child's implementation. Internals may be rebuilt wholesale;
  the test should not notice.
- **The estate split applies per behaviour:** the validation test
  proves the contract for legitimate inputs; the adversarial
  counterpart attacks it — empty and out-of-range values,
  wrongly-shaped dictionaries, calls in the wrong state, work
  after `queue_free`. A cycle that lands only the validation half
  is half done, and the record says so.
- **Scene tests are tracer bullets:** the first cycle for a scene
  instances it and asserts one observable behaviour end to end
  (signal emitted, state reached), proving the wiring before any
  depth is built on it.
- **Waits are bounded:** assertions `await` a signal or a state
  with a named maximum in frames or seconds. A test that can hang
  the suite is a defect in the test.

## Gate

- Per cycle: `timeout 300 godot --headless --path <project> -s addons/gut/gut_cmdln.gd -gtest=res://test/<file>.gd -gexit`
  shows the RED failure before the production change and the
  GREEN pass after it — both observed and recorded, not assumed.
  Gate on GUT's own summary line and the log's freedom from
  `SCRIPT ERROR`, not on the process exit code alone.
- Per landing: the full suite (`-gdir=res://test`) green, zero
  failing, orphan count read and explained, and every GDScript
  file clean under the Tiger Style pair's review. Gate numbers
  (passing/failing counts) are quoted in the record — or the
  cycle didn't happen.

## Pitfalls

- **Production code first, test retrofitted** — the retrofitted
  test ratifies whatever the code does, bugs included. Catch:
  the recorded RED observation; a test never seen failing is not
  a TDD test.
- **A cycle that swallows a refactor** — behaviour change and
  cleanup in one step make a red suite un-diagnosable. Catch:
  refactor is a separate, named, post-green step.
- **Testing the double** — stubbing the very script under test or
  its internal collaborators, then asserting on the stub. Catch:
  doubles only at system boundaries (files, network, time,
  randomness); scene tests instance the real scene.
- **Deleting or weakening a failing test to land** — never. A
  test contradicting the intended contract is a design question
  to surface, not an obstacle to remove.
- **Editor-green, headless-red** — a cycle verified only by
  pressing play in the editor leaves no evidence and misses
  export-only behaviour. All gate runs are headless and logged.

## Guardrails

- Preconditions: a seam is agreed and recorded before the cycle starts, and the cycle's test names the smallest contract increment at that seam.
- Forbidden: production code written before its test, with the test retrofitted to ratify whatever the code does; a refactor folded into a behaviour change in the same step; stubbing the very script under test or its internal collaborators and asserting on the stub; deleting or weakening a failing test to land.
- Stop conditions: the RED run does not fail, or fails for a harness reason rather than the named behaviour — the cycle stops and the harness or test is fixed first; a test that contradicts the intended contract stops the cycle as a design question, never an obstacle to remove.
- Owner-escalation acts: changing the intended contract a test encodes, and accepting a cycle whose RED was never observed, are the Owner's acts; this skill runs the loop inside the gates and names failures.

## Outputs

- Artefacts: the cycle's production change with its GUT test written first, the adversarial counterpart added in the same cycle, and the cycle record — the RED observation, the GREEN pass, the refactor step where taken, and the landing counts (passing/failing, orphan count).
- Homes: scripts and tests in the project tree (tests under test/); the cycle record in the calling lane's record.
- Formats: headless GUT runs per the Gate — per-file during the cycle, the full -gdir suite per landing — gated on GUT's own summary line and the log's freedom from SCRIPT ERROR, not the exit code alone.
- Verification: the Gate: the RED failure is observed and recorded before the production change and the GREEN pass after it; per landing the full suite is green with zero failing, the orphan count read and explained, gate numbers quoted in the record, and every GDScript file clean under the Tiger Style pair's review.
- Failure output: the missing observation named — a RED never seen, counts not quoted, an orphan count unexplained — never a cycle described as TDD on an editor-only green.
