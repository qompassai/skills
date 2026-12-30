---
name: dev-nix-tdd-drive-development
description: >-
  Drive Nix development check-first: a failing flake check or evaluation
  test is written before the expression that makes it pass (RED), the
  production change is the minimum expression change that turns it green
  (GREEN), and refactoring — nixfmt, statix, deadnix, Tiger Style cleanup
  — happens only under a green nix flake check. Adapts the project TDD loop
  into Nix idiom, with forced evaluation so lazy values cannot fake a RED
  or a GREEN. Use when implementing, bug-fixing, or refactoring flakes,
  lib functions, derivations, or modules test-first. Trigger keywords: Nix
  TDD, check-first, red-green-refactor, failing check first, nix flake
  check.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# Nix TDD — check-first flake development

One job: no Nix expression in this project lands ahead of the check
that specifies it. This skill adapts the agnostic loop in
`dev-tdd-run` into Nix idiom — it does not rproject that skill;
where the loop's rules (seams agreed first, anti-patterns,
boundary-only mocking) are in question, `dev-tdd-run` governs.
What Nix changes is the shape of a test: the RED is a failing
flake check or evaluation test, the GREEN is the minimum
expression change, and the refactor step is the one Tiger Style
(`dev-nix-tiger-style-apply-tiger-style`) already names.

## The cycle

1. **RED — one failing check, failing for the right reason.**
   Write a single check naming the next behaviour: an evaluation
   test case for a pure function, a flake check for a derivation
   or package behaviour, an instantiation case for a new system.
   Run it — `nix build .#checks.<system>.<name>` or
   `nix flake check` — and read the failure: an evaluation error
   naming the missing attribute, or an assertion failure on the
   behaviour itself. A check that fails because the flake does
   not parse, or that passes immediately, is not a RED — fix the
   check first.
2. **GREEN — the minimum expression change.** Change only what
   turns that check green: one function body, one derivation
   field, one option default. No speculative generality, no
   neighbouring cleanup, no second behaviour. Hard-coding a value
   to pass is a smell that the check is too weak — strengthen the
   check (a second case, a boundary case) rather than generalising
   blind.
3. **REFACTOR — cleanup under green.** With the whole
   `nix flake check` passing: run `nix fmt`, clear `statix` and
   `deadnix` findings, name the bounds, split an over-long
   function. Re-run the full check set after each refactor step;
   a red check during refactor means the step changed behaviour —
   revert the step, not the check.
4. **Repeat at the next behaviour.** One cycle per increment. A
   bug fix starts the same way: a check that reproduces the bug
   and fails (investigate-and-reproduce first — the reproduction
   IS the RED), then the fix.

## Nix idiom for the checks

- **Seams are flake outputs.** A test lives at a public boundary:
   a `lib` function's return value, a package's built output, a
   module's evaluated options, a check's exit status. Never test
   by reaching into a `let` binding or a derivation's internals.
- **Eval checks for pure logic, build checks for derivations.**
   The cheapest level that can falsify the claim (per
   `dev-nix-testing-write-tests`); a cycle does not boot a VM
   test to drive a pure function.
- **Force what you claim.** Laziness means a constructed attrset
   proves nothing about its fields; a RED/GREEN observation on an
   unforced value is no observation. Force bounded values with
   `builtins.deepSeq` where the contract needs the fields.
- **The project split, per cycle:** for every behaviour, the
   validation case proves the contract for blessed inputs and
   the adversarial case attacks it — missing or unknown fields,
   absent vs `null` vs `false`, a bound at its limit and one past
   it, an input that must return `{ ok = false; error = ...; }`.
   A cycle that lands only the validation case is half done.
- **Checks are part of the deliverable** — never deleted,
  weakened, or made unconditional (`touch $out` first) to make a
  cycle pass. A check that contradicts the intended contract is
  a design question to surface, not an obstacle to remove.

## Gate

- Per cycle: the named check is observed RED before the
  expression change and GREEN after it — both run, not assumed
  (`nix build .#checks.<system>.<name>` or `nix flake check`,
  with the failing/passing output in the record).
- Per landing: full `nix flake check --no-write-lock-file`,
  `nix fmt -- --check flake.nix`, `statix check .` and
  `deadnix --fail .` clean, and the lock unchanged unless the
  cycle named an input change (pin moves are batch acts under
  `dev-nix-flake-bump-inputs`, never a TDD side effect).
- Gate numbers in the record: checks run, checks passed, and the
  validation/adversarial split of the cases the cycle added.

## Pitfalls

- **Expression first, check retrofitted** — the retrofitted check
  ratifies whatever the expression happens to do. Catch: the RED
  observation in the gate; a check never seen failing proves
  nothing.
- **A cycle that swallows a refactor** — behaviour change and
  cleanup in one step make a red check un-diagnosable. Catch:
  refactor only under green, one step at a time.
- **Lazy false RED/GREEN** — the check constructs a value but
  never forces the field that carries the behaviour, so it
  passes (or fails) without touching the claim. Catch: force the
  claimed field before calling the observation real.
- **Deleting or weakening a failing check to land** — never. See
  the idiom section: surface the contract question instead.

