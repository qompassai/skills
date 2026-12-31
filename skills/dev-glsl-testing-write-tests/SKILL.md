---
name: dev-glsl-testing-write-tests
description: >-
  Write GLSL shader tests in the estate split, half validation and half adversarial: compile gates across the declared target matrix with glslangValidator and glslc, spirv-val on shipped SPIR-V, golden-image and render-diff tests with named tolerances, and adversarial inputs — hostile uniforms, NaN and Inf values, out-of-range data, malformed shader text, and negative shaders that must fail to compile. Use when adding tests for a shader, pass, or pipeline, building a golden-image harness, or completing a test set that only covers happy paths. Trigger keywords: shader tests, golden image, render diff, compile matrix, negative shader.
license: MIT
compatibility: >
  Requires the Khronos shader toolchain named in dev-glsl-tiger-style-apply-tiger-style (glslangValidator, glslc where the project builds with shaderc, spirv-val, glsl_analyzer) and the host project's own toolchain for its build and test gates. Tool versions are pinned in the test record; a matrix that changes because a validator changed is a finding, not a pass.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# GLSL testing — compile gates, goldens, and adversarial inputs

One job: give a shader a test set that can actually catch it being
wrong. GLSL fails in three different places — it does not compile on
some target, it compiles and renders the wrong image, or it compiles,
renders, and breaks on inputs the author did not imagine — so the
suite has a layer for each, and the estate split runs through all of
them: **half validation, half adversarial, by count of intent.**

This skill composes `dev-glsl-tiger-style-apply-tiger-style`, whose
output contract the validation half proves, and feeds
`dev-glsl-tdd-drive-development`, which runs these tests test-first.

## Layer 1 — compile gates (the cheapest truth)

- Every stage compiles across the **full declared target matrix**
  (desktop 330/450/460 and/or ES 3.0/3.1, per the shader's contract
  header) with `glslangValidator`, and with `glslc` where the project
  builds with shaderc. Zero errors, zero new warnings.
- Every shipped SPIR-V artifact passes `spirv-val`.
- **Negative shaders are tests too:** a variant with a removed
  precision declaration, an implicit conversion the contract forbids,
  an undeclared extension, or a binding collision must *fail* the
  gate. A gate that has never been seen rejecting anything is an
  assumption, not a gate — each negative case names the diagnostic
  class it expects, not an exact message string.
- Pin tool versions in the test record; a matrix that changes because
  the validator changed is a finding, not a pass.

## Layer 2 — golden-image and render-diff tests

- A golden is a rendered frame from a fixed scene, fixed uniforms,
  fixed resolution, and a fixed driver target, stored with the source
  hash and tool versions that produced it.
- The diff is a stated metric with a **named tolerance**: per-channel
  maximum delta and a permitted fraction of pixels over a smaller
  delta, chosen from a measured noise floor (driver contraction and
  precision variance), never from "looks close". A tolerance with no
  measured basis is tightened or the golden is regenerated on the
  reference driver — tolerances are never loosened to make a red
  diff green.
- Test the frame the shader exists for, plus its named edge frames:
  the grazing angle, the instant of contact, the value at the ramp
  step. Structure is checked in a neutral/debug view before grade,
  so a diff localises to mechanism rather than taste.
- Goldens are regenerated only through a named act: the change that
  alters the intended image lands, its diff is reviewed frame by
  frame, and the new golden records the change's name. Silent
  regeneration is deleting a test.

## Layer 3 — host-binding tests

The shader/host seam fails silently more often than shaders fail
loudly: test that every block's host struct matches the declared
std140/std430 offsets, that every uniform the host sets exists in the
shader (and the reverse for required uniforms), and that a failed
pipeline build reaches the named fallback shader.

## The adversarial half

For every behaviour the validation half proves, attack it:

- **Hostile uniforms:** NaN, +Inf, −Inf, negative sizes, zero
  resolution, time at its maximum and wrapped, indices at and past
  the named maximum. The shader's contract states what happens
  (clamp, reject, defined colour); the test pins that behaviour.
- **Malformed inputs:** truncated shader text, wrong `#version`,
  duplicate bindings, textures of the wrong format or size zero.
- **Boundary geometry and data:** empty draws, single-vertex draws,
  degenerate triangles, all-zero normals and tangents.
- **Divergence probes:** inputs engineered so neighbouring fragments
  take different branches around derivative or implicit-LOD code the
  header claims is uniform-flow only.

## Placement and naming

Compile and negative tests live with the shader sources as a named
test list the build runs; golden scenes and goldens live under the
project's test assets with their provenance record; binding tests
live with the host tests. Test names state the contract:
`ramp_step_at_boundary_holds`, `nan_time_uniform_clamps_not_black`.

## Dynamic tool loading

Default surface: `glslangValidator`, `glslc`, `spirv-val`. The render
harness and image-diff tooling load only for golden work; host test
runners load only for binding tests.

## Gate

- `glslangValidator` (and `glslc` where applicable) across the full
  declared matrix: zero errors, zero new warnings; every negative
  shader rejected with its expected diagnostic class.
- `spirv-val` clean on every SPIR-V artifact under test.
- Golden suite: every golden within its named tolerance on the
  reference driver; the diff report lists per-golden max delta and
  over-tolerance pixel fraction — numbers, not verdicts by eye.
- Split check: the test list is counted and reported half validation,
  half adversarial; a suite that cannot show the count is half done.

## Pitfalls

- **Compile-only testing** — most shader defects render; they do not
  fail compilation. Catch: no shader is tested until a golden or a
  binding test also covers it.
- **Tolerance by vibes** — a loose diff passes real regressions, a
  zero diff fails on driver noise. Catch: measured noise floor,
  named numbers.
- **Golden laundering** — regenerating goldens to absorb an
  unintended change. Catch: regeneration is a named act tied to an
  intended image change.
- **Testing on one driver and claiming the matrix** — the matrix is
  the targets in the contract header, run, with versions recorded.

## Guardrails

- Preconditions: the declared target matrix and each golden's tolerance are settled first — tolerances from a measured noise floor, named per golden — and negative shaders name the diagnostic class they expect.
- Forbidden: expected values recomputed from the shader under test instead of independent fixtures; loosening a tolerance to pass a failing golden; a compile gate that has never been seen rejecting a negative shader presented as proven; an all-validation suite presented as complete.
- Stop conditions: any matrix target errors, a negative shader compiles, spirv-val is not clean, or a golden exceeds its tolerance — the suite stops at that line instead of being reported green; the validation/adversarial count cannot be shown — the suite is reported half done.
- Owner-escalation acts: changing a golden's named tolerance, and accepting a suite whose split is not half validation / half adversarial, are the Owner's acts; this skill writes tests inside the gates and names failures.

## Outputs

- Artefacts: the shader test set — compile-matrix gates with negative shaders, golden-image/render-diff tests with named tolerances, host-binding tests, and the adversarial half — plus the gate report with the diff numbers and the counted validation/adversarial split.
- Homes: the project tree (tests beside the shaders they gate); the gate report in the calling lane's record.
- Formats: glslangValidator (and glslc where applicable) across the full declared matrix, spirv-val on shipped SPIR-V, golden diff reports listing per-golden max delta and over-tolerance pixel fraction.
- Verification: the Gate: zero errors and zero new warnings across the matrix, every negative shader rejected with its expected diagnostic class, spirv-val clean, every golden within tolerance on the reference driver, and the split counted and reported half/half by intent.
- Failure output: the failing line named with its numbers — a matrix error, an accepted negative shader, an over-tolerance golden, an uncounted split — never a suite described as green on a partial read.
