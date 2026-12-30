---
name: dev-wgsl-testing-write-tests
description: >-
  Write tests for WGSL shaders in the project shape: naga parse and
  validation gates, host-layout match checks, portability checks,
  and golden-image or render-diff tests, split half validation and
  half adversarial. Covers hostile uniform values, NaN and Inf
  inputs, out-of-range indices, oversized workgroups, and shaders
  that validate but render wrong. Use when testing a WGSL shader,
  adding a shader test suite to an app, or reviewing shader tests
  that only check compilation. Trigger keywords: WGSL tests, naga
  gate, golden image, render diff, shader portability test,
  adversarial uniforms.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# WGSL testing — validation gates and golden images

One job: a WGSL shader is tested at every seam where it can fail —
it can fail to parse, fail to validate, mismatch its host layout,
break on another backend, or validate cleanly and still render the
wrong pixels. A suite that only checks compilation tests one seam
of five. This skill carries the project test split into shader work:
**half validation, half adversarial**, by count of intent.

## The seams, and the test at each

1. **Parse/validate gate (naga).** Every shader file is stripped of
   host preprocessor lines (Bevy `#import`), given the host-supplied
   structs it expects, and run through naga parse plus validation
   in the test suite — not by hand. A shader added without a gate
   entry fails the suite by construction (enumerate the shader
   directory; do not list files by hand).
2. **Host-layout match.** For each uniform/storage struct, a test
   asserts the host struct's size and field offsets equal the WGSL
   struct's (16-byte alignment, explicit padding). Layout drift is
   silent corruption; this test is what makes it loud.
3. **Portability.** A test rejects banned constructs for the
   claimed backend set (`f64`, unguarded dynamic indexing, subgroup
   operations without the named extension) and, where the toolchain
   allows, validates the shader translated for each target backend.
4. **Golden image / render diff.** Each visual effect renders a
   fixed scene with fixed uniforms offscreen and compares against
   a committed golden image within a stated per-channel tolerance
   and a stated maximum fraction of differing pixels. Goldens are
   regenerated only by a named act with the diff shown — never by
   a failing test run on its own.
5. **Host integration.** The pipeline is created through the real
   host path (wgpu or Bevy material) in a headless test, so a
   binding or layout error fails here, not on a user's machine.

## The project split

- **Validation half:** known uniforms produce the golden frame;
  boundary-legitimate values (zero time, period at its named
  minimum, fully transparent colour) render as specified; every
  entry point validates for every claimed backend.
- **Adversarial half:** hostile or degenerate inputs the contract
  must survive — NaN and Inf in uniforms, zero or negative period
  (division guard), colour components outside [0,1], indices at
  and past a buffer's end, workgroup counts past the adapter limit,
  empty storage buffers. Each adversarial case asserts the contract
  outcome: a defined fallback, a clamped result, or a clean
  host-side rejection — never "does not crash on my machine" as the
  only assertion. Where behaviour is genuinely backend-defined,
  the test pins the project's chosen behaviour and names the
  divergence in a comment.

## Writing the tests

- Tests live in the app's `tests/` (host integration, layout,
  golden image) and run under `cargo test --locked`; the naga gate
  may also run as a standalone script step in the same command.
- Golden scenes are minimal and deterministic: fixed seed, fixed
  time uniform, no wall-clock, no unseeded randomness.
- One behaviour per test, names that state the contract
  (`nan_uniform_yields_fallback_colour`,
  `period_zero_is_guarded_not_infinite`).
- Expected pixels come from the golden file — an independent
  artefact reviewed by eye once — never recomputed by re-running
  the shader's own math in the test (that is tautological).

## Gate

- `cargo test --locked` for the app, with the shader suite green:
  naga gates, layout match, portability, golden diff, integration.
- The suite enumerates shaders from the directory: adding a WGSL
  file with no tests turns the suite red.
- Split check: validation and adversarial cases are both present
  per effect; an all-validation suite is reported half done.

## Pitfalls

- **Compilation-only testing** — validates, renders wrong, ships.
  Catch: seam 4 exists for every visual effect.
- **Golden regenerated to make red green** — the test then ratifies
  the bug. Catch: regeneration is a named act with the diff shown.
- **Tautological expected values** — recomputing the shader's math
  in Rust can never disagree with the shader. Catch: goldens and
  literals from an independent source.
- **Hand-listed shader files** — the new shader silently has no
  gate. Catch: directory enumeration in seam 1.
- **Tolerance set to pass** — a diff tolerance widened until any
  output passes tests nothing. Catch: tolerance is stated in the
  contract and changed only with the golden, by the named act.
