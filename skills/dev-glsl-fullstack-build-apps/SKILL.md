---
name: dev-glsl-fullstack-build-apps
description: >-
  Build a full-stack graphics application with GLSL shaders as one tier: shader authoring across stages, glslangValidator/glslc compile gates, SPIR-V validation, host-side binding and uniform management, and hot-reload discipline. Composes the GLSL studies reference and Tiger Style GLSL skills. Use when scaffolding or extending an app whose rendering is GLSL (OpenGL, Vulkan via SPIR-V, or GLSL ES), wiring shaders into a host program, or adding a stage, pass, or material to an existing pipeline. Trigger keywords: GLSL pipeline, shader stages, host binding, hot reload, full-stack graphics app.
license: MIT
compatibility: >
  Requires the Khronos shader toolchain named in dev-glsl-tiger-style-apply-tiger-style (glslangValidator, glslc where the project builds with shaderc, spirv-val, glsl_analyzer) and the host project's own toolchain for its build and test gates. Tool versions are pinned in the test record; a matrix that changes because a validator changed is a finding, not a pass.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# GLSL full-stack build — shaders as one tier of the app

One job: build the whole graphics app, not a shader in isolation.
The shader tier (vertex, fragment, and where used geometry, tessellation,
and compute stages) is one layer of a stack that also has a host entry
point, a pipeline/resource layer, an asset and data path, and tests
wired in from day one. A shader that compiles but has no host binding,
no fallback, and no gate is not a built feature.

This skill composes two existing estate skills and does not restate
them: `dev-glsl-studies-reference-techniques` finds and translates the
technique (mechanism first, re-authored, attribution carried), and
`dev-glsl-tiger-style-apply-tiger-style` governs every shipped shader
(contract header, explicit layout and binding, bounded work, precision
and determinism stories). Testing and test-first work belong to
`dev-glsl-testing-write-tests` and `dev-glsl-tdd-drive-development`.

## The stack shape

- **Host entry / API tier:** window and context or Vulkan instance and
  device setup, the render loop, error handling, and the named safe
  fallback shader the host uses when a pipeline fails to build. The
  host owns capability checks for every extension and feature a shader
  declares.
- **Pipeline tier:** program/pipeline objects built from stage files,
  pipeline state stated in code (blend, depth, cull, topology), and a
  registry mapping material or pass names to pipelines so a missing
  pipeline is a named error, never a silent black frame.
- **Shader tier:** one stage per file, shared code in named include
  units the build assembles. Every file opens with the Tiger Style
  contract header: `#version`, extensions, stage interface, precision
  story, derivative uses, bounds.
- **Binding / data tier:** uniform blocks in `std140`/`std430` with
  explicit bindings, host structs matching field-for-field with the
  offsets written in a comment, textures and buffers with named
  owners and lifetimes. No compiler-assigned location or binding the
  host depends on.
- **Asset tier:** shader sources are build inputs with hashes; SPIR-V
  artifacts are build outputs, versioned with the tool versions that
  produced them. Runtime-compiled shader text from user data is out
  of contract.
- **Tests from day one:** the compile matrix and at least one golden
  or host-binding test exist before the second pass is added, per
  `dev-glsl-testing-write-tests`.

## Procedure

1. **Declare the target set first.** Desktop core (330/450/460)
   and/or GLSL ES (3.0/3.1), the stages in the pipeline, and the host
   API that consumes them (OpenGL, Vulkan via SPIR-V, WebGL-adjacent
   ES). Every later gate runs against exactly this set.
2. **Scaffold the tiers in order:** host entry with fallback shader,
   pipeline registry, one minimal stage pair, binding structs, then
   the compile gate. Get the empty app rendering the fallback and
   one real pass before adding features.
3. **Author each stage under Tiger Style.** Find the technique in
   the studies corpus where one exists; re-author the mechanism,
   never copy the study file. Contract header first, then constants
   with units, blocks, helpers, `main` last.
4. **Wire the binding deliberately.** Add the block to the shader and
   the matching host struct in the same change; verify offsets
   against the header comment; name the uniform maximum for every
   loop bound the host can influence.
5. **Compile-gate every change** (Gate section below) across the full
   declared matrix, and run `spirv-val` on every shipped SPIR-V
   artifact.
6. **Add passes one at a time,** each with its pipeline state stated,
   its golden or binding test, and its fallback behaviour named.
7. **Close with the screenshot gate:** a compiled shader has not been
   seen. Render on target hardware (or the estate's named stand-in)
   and check the frame the pass exists to produce.

## Hot reload discipline

Hot reload is a development convenience, never a shipping path.
Reload watches source files, recompiles through the same gate as the
build, and swaps the pipeline only on a clean compile: a failed
reload keeps the last good pipeline live and reports the compiler
log, it never blanks the frame or falls back silently. Reload state
(uniform values, textures, framebuffers) is host-owned and survives
the swap by construction, not by re-upload luck. The frozen shipping
build does not watch anything: sources are hashed, compiled once,
and the artifacts ship with their tool versions recorded.

## Dynamic tool loading

Default surface: `glslangValidator`, `glslc`, `spirv-val`, and the
host build command. `glsl_analyzer` (LSP) and `clang-format` load when
editing shader text; render and screenshot tooling loads only for
the screenshot gate; the studies corpus is read only when a technique
must be found.

## Gate

- Compile matrix: `glslangValidator -V <stage-file> -o <out.spv>`
  for each Vulkan-target stage, `glslangValidator <stage-file>` for
  each desktop/ES target — zero errors, zero new warnings, across
  every declared target, not only the developer's driver.
- `spirv-val <out.spv>` clean on every shipped SPIR-V artifact.
- Host gate: the host project's own build and test commands pass
  (bounded: the pipeline/binding test subset by name during
  iteration, the full suite at landing).
- Screenshot gate: one rendered frame per new pass, checked against
  what the pass is for; golden diffs follow
  `dev-glsl-testing-write-tests` tolerances.

## Pitfalls

- **Shader-first, host-later** — stages written with no binding
  contract drift from the host structs; offsets break silently.
  Catch: scaffold the binding tier with the first stage pair.
- **One-target validation** — a shader green on desktop 460 only is
  validated for desktop 460 only; ES precision and driver corners
  are untested claims. Catch: the declared matrix is the gate.
- **Reload as architecture** — shipping the watcher, or state that
  only survives because reload re-uploads it. Catch: frozen build,
  host-owned state.
- **Silent fallback** — a failed pipeline swap or build that renders
  black without a named error hides the defect at the worst layer.
  Catch: named fallback shader, named error, compiler log surfaced.

## Guardrails

- Preconditions: the target set and host API are declared before authoring — desktop/ES/Vulkan targets from the brief — and the spec (stack shape, data fields, pipeline registry) exists before the shader tier is built.
- Forbidden: a shader shipped without its host binding, pipeline registration, or named fallback; runtime compilation of user-supplied shader text (shader source is untrusted code a driver compiles — it is read statically and re-authored, never executed); hot-reload machinery leaking into the frozen shipping build.
- Stop conditions: any compile-matrix target errors or adds warnings, spirv-val is not clean, or the host gate fails — the pass stops at that gate line instead of being described as built.
- Owner-escalation acts: choosing the shipped target set, accepting a known gate failure as a limitation, and admitting any external shader through intake are the Owner's acts; this skill builds inside the gates and names failures.

## Outputs

- Artefacts: the graphics app as one stack — host entry and fallback, pipeline registry with state stated in code, shader stages under Tiger Style contract headers, host bindings verified field-for-field — plus the gate evidence (compile matrix, spirv-val, host tests, one screenshot per new pass).
- Homes: the project tree; gate evidence in the calling lane's record.
- Formats: glslangValidator per declared target (with -V for Vulkan stages), spirv-val on shipped SPIR-V, the host build/test commands, and a rendered screenshot checked against the pass's purpose.
- Verification: the Gate: zero errors and zero new warnings across the full declared matrix, spirv-val clean, host build/test subset passing (full suite at landing), and the screenshot gate per new pass.
- Failure output: the failing target or gate line named with its output — never an app described as built on a partial matrix.
