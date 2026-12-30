---
name: dev-wgsl-fullstack-build-apps
description: >-
  Build a full-stack application whose shader tier is WGSL on the
  project WebGPU release target: author the WGSL, gate it with naga
  parse and validation, bind it from the host (Rust/wgpu or Bevy),
  and wire golden-image and portability tests from day one. Composes
  the Bevy shader skill and WGSL Tiger Style into one pipeline:
  shader contract, uniform and storage layout, bind groups, host
  binding, fallback material, and backend coverage. Use when adding
  a WGSL shader tier to an app, wiring a new render or compute
  pipeline, or porting a shader effect to the WebGPU target. Trigger
  keywords: WGSL, WebGPU, full-stack shader, naga validation, wgpu
  pipeline, bind group, golden image.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# WGSL full-stack build — WGSL as the shader tier of an app

One job: land an application whose shader tier is WGSL, built as one
pipeline — WGSL source, naga gates, host binding, and tests — never
as a shader pasted into a host that was never checked against it.
WGSL is the shader tier of a full-stack app here: the layers below
it (host entry, pipeline setup, asset loading) and above it (the
pixels a user sees) are part of the build, not afterthoughts.

This skill ADAPTs two existing project skills into that pipeline:
`dev-wgsl-bevy-write-shaders` supplies the Bevy authoring loop
(write, strip `#import`, validate, wire the material, screenshot),
and `dev-wgsl-tiger-style-apply-tiger-style` supplies the code
standard (contracts first, alignment discipline, bounded work,
portability). Where the host is plain wgpu rather than Bevy, the
same steps apply with the wgpu pipeline and bind-group calls in
place of the Bevy material derive.

## The pipeline

1. **Contract first.** Before any WGSL, write the shader contract:
   entry points and stages, every binding (group, binding number,
   type, owner), uniform/storage layout with sizes, backends
   targeted (the project WebGPU release target first; GLES3/Android
   as the portability constraint), maximum per-pixel or per-invocation
   work, and the fallback on shader-creation failure — a safe
   material or a plain error surface, never a silent black screen.
2. **Author the WGSL.** Follow Tiger Style: 16-byte uniform
   alignment (prefer `vec4<f32>` over `vec3<f32>`, explicit `_pad`
   fields, largest-first ordering), named constants with units,
   guarded divisions, statically bounded loops, no float equality,
   no `f64`, no dynamic indexing or subgroup work without a named
   backend plan. Document the bind-group layout in a header comment.
3. **Gate with naga before any host code.** Strip Bevy `#import`
   lines (they are not WGSL), inject any host-supplied struct the
   shader expects, and run naga parse plus validation. A shader
   that has not validated is not wired — naga before Rust, always.
4. **Bind from the host.** The host struct matches the WGSL struct
   field-for-field (order, types, padding): in Bevy, a `ShaderType`
   uniform on an `AsBindGroup` material registered with its plugin;
   in plain wgpu, the matching bind-group layout and pipeline
   descriptor. Systems that touch materials in headless tests use
   the optional-resource form so a missing plugin does not panic.
5. **Tests wired from day one.** Add the shader to the testing
   skill's suite (`dev-wgsl-testing-write-tests`): naga gates,
   portability checks, and at least one golden-image or render-diff
   case per visual effect. A build with no test wired is not done.
6. **Verify visually on target.** Naga cannot catch a shader that
   compiles and looks wrong. Capture the rendered frame on the
   WebGPU target (and the fallback backend where one is claimed)
   and compare it against the golden reference.

## Project shape

- `shaders/` — WGSL sources, one effect per file, contract comment
  at the head of each file.
- Host crate — pipeline/material code beside the asset loading that
  feeds it; shader paths are named constants, not string literals
  scattered through systems.
- `tests/` — the shader test suite (naga, portability, golden
  image) lives with the app's other tests and runs in the same gate.
- Fallback — the safe material or error surface named in the
  contract, implemented in the same change as the shader.

## Dynamic tool loading

Minimal default surface: file read/write, a shell, and naga. Load
wgsl-analyzer diagnostics when editing in the editor context; load
the browser/WebGPU capture route only for the visual-verification
step; load the red-team skill (`dev-wgsl-redteam-attack-shaders`)
only when the contract names hostile-input exposure (user-supplied
uniforms, shared buffers).

## Gate

- `naga <shader>.wgsl` (imports stripped, host structs injected)
  prints validation success for every shader in the change.
- Host build and tests: `cargo test --locked` for the host crate,
  including the shader suite from step 5.
- A captured frame on the WebGPU target matches the golden
  reference within the testing skill's stated tolerance.
- Tiger Style review clean per
  `dev-wgsl-tiger-style-apply-tiger-style` (alignment, bounds,
  fallback, portability checklist).

## Pitfalls

- **Wiring before validating** — host code built around an invalid
  shader wastes the whole cycle. Catch: step 3 is a hard order.
- **Host/WGSL layout drift** — one reordered field silently shifts
  every later uniform. Catch: field-for-field check in the gate,
  padding fields named, never anonymous.
- **Shader with no fallback** — creation failure becomes a black
  screen. Catch: the contract names the fallback before authoring.
- **Visual claim without a capture** — a validated shader can still
  render wrong. Catch: step 6; no capture, no done claim.
