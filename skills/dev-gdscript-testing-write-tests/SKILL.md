---
name: dev-gdscript-testing-write-tests
description: >-
  Write tests for GDScript and Godot 4 projects in GUT idiom: unit
  tests for scripts and logic, scene tests that instance real
  scenes and drive them through their public surface, signal
  watching, doubles and stubs at system boundaries only, and
  parameterized cases. Carries the project test split — half
  validation, half adversarial — into Godot: malformed save data,
  out-of-range values, wrong-state calls, freed-node and
  missing-resource cases beside the happy path. Use when writing,
  completing, or reviewing a Godot test suite. Trigger keywords:
  GUT, GutTest, unit test, scene test, test suite, Godot testing,
  assert_eq, watch_signals, headless test run.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# GDScript testing — GUT, unit and scene, half adversarial

One job: a Godot test suite that would catch the bugs the project
will actually have — logic errors in scripts, broken scene wiring,
and hostile or corrupt input — written in GUT's idiom and run
headlessly with recorded counts.

GUT (Godot Unit Test) is the project's GDScript test framework:
test scripts extend `GutTest`, live under `test/` mirroring the
code they cover, and run from the command line with
`addons/gut/gut_cmdln.gd`. This skill is project-authored; the
method it adapts is the project's standing test discipline — the
50/50 split from `dev-tdd-run` — expressed in GUT. Code standard:
`dev-gdscript-tiger-style-apply-tiger-style`. Test-first work is
`dev-gdscript-tdd-drive-development`; this skill is the reference
for tests written in any order.

## The project split, in GUT idiom

Every behaviour gets both halves, by count of intent:

- **Validation half** — the contract holds for legitimate inputs:
  correct results, correct state transitions, signals emitted with
  the right arguments, scenes instanced and behaving as specified.
- **Adversarial half** — the contract survives attack: empty,
  oversized, and out-of-range values; dictionaries with missing,
  extra, or wrongly-typed keys (the shape of every tampered save);
  calls in the wrong state or order; operations after `queue_free`;
  missing resources and null collision shapes; physics and frame
  counts at the named bound and one past it.

A suite that only validates is half done, and is reported as such.

## Unit tests — scripts and logic

- One `GutTest` script per unit under test; test functions are
  `test_*`, one behaviour each, named for the contract
  (`test_empty_name_is_rejected`, `test_damage_clamps_at_zero`).
- Arrange-Act-Assert, with expected values from an independent
  source — a literal from the spec or a hand-worked example —
  never recomputed the way the code computes them (a tautological
  test passes by construction and catches nothing).
- Assert on values, state, and returned error codes, not on
  internal call sequences. GDScript has no typed error variants;
  the contract is the documented return value or the documented
  state after rejection, and the test pins exactly that.
- Parameterize the boundary sweep instead of copying tests:
  GUT's `parameterized` support (or a data array looped inside one
  test with per-case failure labels) covers at-bound, past-bound,
  empty, and maximum in one named case set.
- Pure logic is tested without instancing scenes: scripts that
  need the tree for a pure calculation are refactored until the
  calculation stands alone — the test pressure is the design tool.

## Scene tests — composed behaviour

- Instance the real scene with `add_child_autofree()` (or
  `add_child_autoqfree()` where manual freeing is the point), let
  it enter the tree, and drive it through its public surface:
  method calls, signals, simulated input via
  `Input.action_press` / `parse_input_event` where input is the
  contract, and `await` on frames or signals with a bounded wait.
- `watch_signals(obj)` before the act; assert emission count and
  arguments after. A signal asserted without a watcher is a guess.
- Every wait is bounded: `await wait_seconds(x)` or a frame count
  with a named maximum, so a broken scene fails the test instead
  of hanging the suite. The whole run is bounded again by
  `timeout` at the gate.
- Scene tests assert wiring, not internals: the collision shape
  exists and is on the agreed layer/mask, the child the script
  reaches for by path exists, the exported properties the spec
  names carry the spec's values.

## Doubles and boundaries

Double or stub only at system boundaries — file access, network
peers, platform services, randomness, time — using GUT's
`double()` / `stub()` on scripts or objects at that boundary.
Never double the unit under test or its internal collaborators;
that tests the double. Where a real instance is cheap (a real
`ConfigFile` against a temp `user://` path), prefer the real one.

## Gate

- Full suite: `timeout 300 godot --headless --path <project> -s addons/gut/gut_cmdln.gd -gdir=res://test -gexit`
  — exit 0 and GUT's summary shows zero failing, zero pending
  without a named reason; totals (passing/failing) are recorded
  verbatim in the report.
- Per file during development: the same command with
  `-gtest=res://test/<file>.gd`.
- The split is counted: the report names validation and
  adversarial counts; an all-validation suite does not pass
  review regardless of its green state.

## Pitfalls

- **Testing the editor, not the export** — behaviour that only
  works under `@tool` or with editor state present. Catch: tests
  run headless against the project as exported code sees it;
  `assert()`-based validation is invisible to release builds and
  is never the mechanism a test relies on.
- **Frame-timing flakiness** — assertions that depend on how many
  frames happened to pass. Catch: await the signal or the state,
  with a bound; never sleep-and-hope.
- **The orphan leak** — instanced nodes never freed pollute later
  tests and GUT reports orphans. Catch: autofree helpers by
  default; orphan count is part of the gate read.
- **Doubling everything** — a suite of stubs that passes while
  the real scenes are broken. Catch: scene tests instance the
  real scenes; doubles live only at boundaries.
- **Deleting a failing test to go green** — never. A failing test
  is evidence about code or contract; surface which, fix that.
