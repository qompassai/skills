---
name: dev-glsl-tdd-drive-development
description: >-
  Drive GLSL shader development test-first: a failing compile gate or golden-image/render-diff test is written before the shader change that passes it, the RED is observed, the shader change is the minimum that turns it GREEN, and refactoring happens only under green renders. Adapts the estate TDD loop (dev-tdd-run) to shader seams — the compile matrix, goldens with named tolerances, and host-binding tests. Use when implementing, bug-fixing, or refactoring a GLSL shader or pass test-first, or reproducing a rendering bug as a failing golden first. Trigger keywords: shader TDD, red-green-render, golden first, failing compile test.
license: MIT
compatibility: >
  Requires the Khronos shader toolchain named in dev-glsl-tiger-style-apply-tiger-style (glslangValidator, glslc where the project builds with shaderc, spirv-val, glsl_analyzer) and the host project's own toolchain for its build and test gates. Tool versions are pinned in the test record; a matrix that changes because a validator changed is a finding, not a pass.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# GLSL TDD — test-first shaders, red-green-render

One job: no estate shader change lands ahead of the test that
specifies it. This skill adapts the estate TDD loop (`dev-tdd-run`)
to the seams a shader actually has, and composes
`dev-glsl-testing-write-tests` for the test forms and
`dev-glsl-tiger-style-apply-tiger-style` for the contract a change
must satisfy. The loop is the estate loop, unchanged in shape: a
failing test first, observed failing for the right reason, the
minimum change that passes it, refactoring only under green.

## The shader seams

A shader's behaviour is observable at three seams, and the brief or
design record names which seam a cycle uses before the cycle starts:

- **Compile seam:** the stage compiles (or a negative variant is
  rejected) across the declared target matrix under
  `glslangValidator`/`glslc`, with `spirv-val` clean. Fast, exact,
  blind to the image.
- **Golden seam:** a fixed scene rendered and diffed against a
  golden within its named tolerance (per-channel max delta,
  over-tolerance pixel fraction, from a measured noise floor). This
  is the seam where most shader behaviour lives.
- **Binding seam:** the host side — block offsets against the
  declared std140/std430 layout, uniforms set in both directions,
  fallback reached on a failed build.

## The cycle

1. **RED — one failing test, failing for the right reason.** Write
   the smallest test naming the next behaviour increment: one ramp
   step, one lighting term, one bound. At the golden seam that means
   adding the scene and its intended golden *expectation* (tolerance
   and the frame region that must change) before the shader change;
   at the compile seam, the stage or variant that must compile or be
   rejected. Run it and read the failure: a compile diagnostic naming
   the missing piece, or a diff showing the intended region wrong.
   A test that passes immediately, or fails because the harness,
   scene, or driver setup is broken, is not a RED — fix the test.
2. **GREEN — the minimum shader change.** Change only what turns
   that test green: no neighbouring cleanup, no second term, no
   speculative generality. Hard-coding a colour to pass a golden is
   a smell that the golden is too weak (one frame, one angle), not a
   shortcut: strengthen the test — a second angle, the edge frame —
   rather than generalising blind.
3. **REFACTOR — cleanup under green renders.** With the compile
   matrix and the golden suite both green, restructure: extract a
   helper, rename to the space-and-units convention, restate a bound.
   Re-run both gates after each step. A red diff during refactor
   means the step changed behaviour — revert the step, not the
   golden.
4. **Repeat at the next behaviour.** A rendering bug fix starts the
   same way: investigate and reproduce first — the reproduction IS
   the RED. Capture the wrong frame as a failing golden (current
   output recorded, intended behaviour as the expectation), confirm
   the mechanism the diff localises, then fix.

## GLSL idiom for the cycle

- **One behaviour per cycle, one seam named.** A cycle that needs
  two seams says so in order: compile RED first (the stage does not
  build), then golden RED (it builds and renders wrong).
- **The estate split inside the cycle:** the validation half proves
  the intended image or compile behaviour; the adversarial half —
  hostile uniforms (NaN, zero resolution, index past the maximum),
  boundary geometry, a negative shader that must be rejected — is
  written in the same cycle, not deferred. A cycle with only
  validation tests is half done.
- **Goldens move only through the cycle.** A golden is regenerated
  when, and only when, a GREEN intentionally changes the image, and
  the regeneration records the change's name. A golden updated to
  absorb an unexplained diff is a deleted test.
- **Tolerances are part of the test,** set from the measured noise
  floor before the cycle, never adjusted inside it to reach GREEN.

## Dynamic tool loading

Default surface: `glslangValidator`, `glslc`, `spirv-val`. The render
harness loads only for golden-seam cycles; host test runners only
for binding-seam cycles.

## Gate

- Per cycle: the RED failure is observed before the shader change
  and the GREEN pass after it, at the named seam — compile matrix
  output, or the golden diff report with its numbers.
- Per landing: full compile matrix green (zero errors, zero new
  warnings), `spirv-val` clean on shipped SPIR-V, golden suite
  within named tolerances on the reference driver, and the cycle's
  adversarial half present in the test list.
- Gate numbers or it didn't happen: a cycle report without the RED
  observation and the diff or compile numbers is an anecdote.

## Pitfalls

- **Shader first, golden retrofitted** — the retrofitted golden
  ratifies whatever the shader happens to render, including its
  bugs. Catch: the RED observation in the gate; a golden never seen
  failing proves nothing.
- **Tolerance tuned inside the cycle** — widening the diff to reach
  GREEN deletes the test while keeping its name. Catch: tolerances
  are set before the cycle, from measurement.
- **A cycle that swallows a refactor** — behaviour change and
  cleanup in one step make a red diff un-diagnosable. Catch:
  refactor only under green, one step at a time.
- **Deleting or weakening a failing test to land** — never. A golden
  that contradicts the intended image is a design question to
  surface, not an obstacle to regenerate away.

## Guardrails

- Preconditions: the seam for the cycle is named and recorded before the cycle starts — compile, golden, or binding — and the test is written before the shader change it specifies.
- Forbidden: shader code written before its test, with the test retrofitted to ratify the code; regenerating or loosening a golden to make a change land; refactoring under a red suite; a cycle whose adversarial half is skipped.
- Stop conditions: the RED run does not fail, or fails for a harness reason rather than the named behaviour — the cycle stops and the harness or test is fixed first; a golden mismatch beyond its named tolerance stops the cycle as a finding, never an obstacle to tune away.
- Owner-escalation acts: changing the intended contract a test encodes, accepting a cycle whose RED was never observed, and changing a golden's tolerance are the Owner's acts; this skill runs the loop inside the gates and names failures.

## Outputs

- Artefacts: the cycle's shader change with its test written first, the adversarial counterpart in the same cycle, and the cycle record — the RED observation, the GREEN pass, compile-matrix and golden numbers, and the landing counts.
- Homes: shaders and tests in the project tree; the cycle record in the calling lane's record.
- Formats: the compile matrix (glslangValidator per target, spirv-val on shipped SPIR-V) and golden diffs with named tolerances (per-channel max delta, over-tolerance pixel fraction) per the Gate.
- Verification: the Gate: the RED failure is observed and recorded before the change and the GREEN pass after it at the named seam; per landing the full matrix is green, spirv-val clean, the golden suite within tolerances on the reference driver, and the adversarial half present in the test list.
- Failure output: the missing observation named — a RED never seen, numbers not quoted — never a cycle described as TDD on an anecdote.
