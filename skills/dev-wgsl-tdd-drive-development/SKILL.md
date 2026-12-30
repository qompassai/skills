---
name: dev-wgsl-tdd-drive-development
description: >-
  Drive WGSL development test-first: a failing naga validation gate
  or golden-image test is written and observed red before the shader
  change that makes it pass, the change is the minimum that turns
  it green, and refactoring happens only under a green suite.
  Adapts the project TDD loop (dev-tdd-run) to shader seams —
  validation, layout, portability, and pixels. Use when implementing
  or fixing a WGSL effect test-first, or when a shader bug needs a
  reproduction test before its fix. Trigger keywords: WGSL TDD,
  test-first shader, failing golden first, red-green shader,
  regression shader test.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# WGSL TDD — test-first shader development

One job: no WGSL change lands ahead of the test that specifies it.
This skill adapts the project TDD loop (`dev-tdd-run`) to the seams
a shader actually has. The loop's rules carry over unchanged —
red before green, one vertical slice at a time, refactoring as a
named post-green step, half validation / half adversarial — and the
shader-specific work is choosing the right seam for the RED and
keeping the change minimum while the suite goes green. The test
suite itself is the one `dev-wgsl-testing-write-tests` defines;
this skill is the order of work, not a second suite.

## The seams a RED can live at

- **Validation seam** — the new shader or construct must pass naga
  parse/validation. RED: the gate entry exists and fails (file
  missing, or validation error naming the missing piece).
- **Layout seam** — a new uniform/storage field must match the host
  struct. RED: the layout-match test fails on size or offset.
- **Pixel seam** — a visual behaviour must render a specified
  result. RED: the golden-image test fails — no golden yet, or the
  diff against the committed golden exceeds tolerance.
- **Contract seam** — a degenerate input must produce the contract
  outcome (fallback, clamp, guarded result). RED: the adversarial
  case fails, e.g. NaN in, unguarded colour out.

## The cycle

1. **RED — one failing test, failing for the right reason.** Pick
   the seam the next behaviour lives at and write the single test
   for the smallest observable increment: one new field, one new
   effect step, one contract case. Run it and read the failure.
   A golden test that fails because the harness cannot create a
   device, or a validation test that passes immediately, is not a
   RED — fix the test first. For a bug fix, the RED is the
   reproduction: investigate and reproduce first, and the test
   that shows the wrong pixels or the validation failure IS the
   start of the cycle.
2. **GREEN — the minimum shader change.** Write only the WGSL (and
   the host binding it strictly needs) that turns that test green.
   No neighbouring effect, no speculative uniform, no cleanup.
   Hard-coding an output colour to pass a golden is a smell that
   the test is too weak: strengthen the test (a second uniform set,
   a second frame time) rather than generalising blind.
3. **REFACTOR — under green only.** With the whole shader suite
   passing, extract a shared function, rename a constant, apply
   Tiger Style (`dev-wgsl-tiger-style-apply-tiger-style`) — one
   step at a time, suite re-run after each. A red suite during
   refactor means the step changed behaviour: revert the step,
   not the test, and never regenerate a golden to absorb a
   refactor's diff without the named golden act from the testing
   skill.
4. **Repeat at the next increment.** One cycle per behaviour. The
   adversarial counterpart of a validation test is owed before
   the work is called done: a cycle that adds a pixel test for
   legitimate uniforms owes its NaN/zero/out-of-range case in the
   same landing.

## Gate

- Per cycle: the RED failure and the GREEN pass are both observed
  in the test run output (`cargo test --locked` for the app suite,
  naga gate included) — not assumed, not reconstructed afterwards.
- Per landing: the full shader suite green — naga gates, layout,
  portability, goldens, adversarial cases — and the validation /
  adversarial split present per effect.
- Gate numbers or it did not happen: the run output is the record.

## Pitfalls

- **Shader first, test retrofitted** — the retrofitted golden
  ratifies whatever the shader renders, including its bugs.
  Catch: the RED observation in the gate; a golden never seen
  failing proves nothing.
- **Regenerating the golden inside GREEN** — that is absorbing the
  behaviour into the expectation. Catch: goldens change only by
  the testing skill's named act, with the diff shown.
- **A cycle that swallows a refactor** — behaviour change and
  cleanup in one step make a red suite un-diagnosable. Catch:
  refactor only under green, one step at a time.
- **Validation-only cycles** — a shader can validate from the first
  minute and render wrong forever. Catch: visual behaviour gets a
  pixel-seam RED, not a validation-seam one.
