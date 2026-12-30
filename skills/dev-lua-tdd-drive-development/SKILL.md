---
name: dev-lua-tdd-drive-development
description: >-
  Drive Lua development test-first in the project shape: a failing
  busted spec is written before the Lua that makes it pass, the
  production change is the smallest one that turns it green, and
  refactoring happens only under a green suite. Covers the
  red-green-refactor cycle in busted idiom (describe/it specs
  under the lua5.1 busted CLI, error-value assertions, host-boundary
  doubles), the half-validation / half-adversarial split inside
  each cycle, and the gate counts that prove a cycle happened. Use
  when implementing, bug-fixing, or refactoring Lua test-first.
  Trigger keywords: Lua TDD, red-green-refactor, failing spec
  first, busted TDD, test-led Lua.
metadata:
  origin_lane: language-skills-programme-20261229
---

# Lua TDD — test-first development, busted idiom

One job: no production Lua in this project lands ahead of the
spec that specifies it. This skill adapts the project TDD loop
(`dev-tdd-run` — the agnostic parent; this skill is its Lua
idiom, and where the two disagree on Lua mechanics, this skill
governs) into busted: a spec that fails for the right reason, the
minimum production change that passes it, then refactoring with
the suite green. Tiger Style Lua
(`dev-lua-tiger-style-apply-tiger-style`) decides what the code
must guarantee; the test split (half validation, half
adversarial, per `dev-lua-testing-write-tests`) decides what the
specs must attack.

## The cycle

1. **RED — one failing spec, failing for the right reason.**
   Write a single `it` naming the next behaviour: the smallest
   observable contract increment (one input class, one error
   return, one boundary). Run it under the lua5.1 busted CLI and
   read the failure: a module-not-found or nil-field error naming
   the missing piece, or an assertion failure on the behaviour
   itself. A spec that fails because the harness is broken — or
   that passes immediately — is not a RED; fix the spec first.
2. **GREEN — the minimum production change.** Write only the Lua
   that turns that spec green. No speculative generality, no
   neighbouring cleanup, no second behaviour. Hard-coding a
   return to pass is a smell that the spec is too weak, not a
   shortcut: strengthen the spec (a second case, the boundary
   case) rather than generalising blind.
3. **REFACTOR — cleanup under green.** With the whole suite
   passing, remove duplication, name the bounds, and apply Tiger
   Style (explicit contracts, bounded work, `nil, err` at
   boundaries). Re-run the suite after each refactor step; a red
   suite during refactor means the step changed behaviour —
   revert the step, not the spec.
4. **Repeat at the next behaviour.** One cycle per behaviour
   increment. A bug fix starts the same way: first a spec that
   reproduces the bug and fails — investigate-and-reproduce
   first, the reproduction IS the RED — then the fix.

## Busted idiom for the specs

- **Placement:** specs under `spec/`, mirroring the module tree,
  `_spec.lua` suffix (the shape is
  `dev-lua-testing-write-tests`'s; this skill does not rproject
  the runner discipline — specs run under the lua5.1 busted CLI,
  never through an editor's embedded runner, sharded per file
  when the suite is large).
- **Shape:** `describe` per module or behaviour, one behaviour
  per `it`, names that state the contract
  (`it("rejects an empty name")`), `before_each` building the
  known state, `after_each` restoring anything global the case
  touched.
- **Errors are values:** assert the `err` return — its kind or
  code field for typed error tables — not prose substrings, and
  assert `nil` first return alongside it. Production contracts
  follow Tiger Style: expected failures return `nil, err`;
  asserts are for programmer error only, and a spec pins which
  is which.
- **The project split, inside the cycle:** the validation spec
  proves the contract for legitimate input; before the cycle
  counts as done, its adversarial sibling attacks it — empty,
  nil, wrong-type, at and past every named bound, hostile
  metatables, the boundary double failing. A cycle that adds
  only a validation spec is half done.
- **Doubles at the boundary:** host and store modules are faked
  with plain tables (stubs/spies where call inspection matters);
  assertions stay on outputs, state, and error values — never on
  the domain's internal call sequence.
- **Bounds are tested, not trusted:** a named limit (a capacity
  constant, a retry count) gets a spec at the limit and one past
  it, in the cycle that introduces the limit.

## Gate

- Per cycle: `busted spec/<module>_spec.lua` (or the project's
  shard for that file) shows the RED failure before the
  production change and the GREEN pass after it — both observed,
  with counts, not assumed.
- Per landing: the full suite green under the lua5.1 busted CLI
  or the sharded harness, per-file counts reported;
  `stylua --check .` clean; LuaLS diagnostics zero.
- Gate numbers or it didn't happen: a cycle with no recorded RED
  observation is reported as unverified, not as TDD.

## Pitfalls

- **Production code first, spec retrofitted** — the retrofitted
  spec ratifies whatever the code happens to do, including its
  bugs. Catch: the RED observation in the gate; a spec never
  seen failing proves nothing.
- **A cycle that swallows a refactor** — behaviour change and
  cleanup in one step make a red suite un-diagnosable. Catch:
  refactor only under green, one step at a time.
- **Asserting on error prose** — message substrings break on a
  wording change and teach nothing about the contract. Catch:
  assert the error value (kind/code), leave wording to the
  surface.
- **Deleting or weakening a failing spec to land** — never. A
  spec that contradicts the intended contract is a design
  question to surface, not an obstacle to remove; specs are part
  of the deliverable, never thinned to make a cycle pass.
