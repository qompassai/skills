---
name: dev-webgpu-capability-build
description: "Build or review WebGPU capability for the project: browser-delivered animation previews, zero-install game playtest surfaces, and portable in-browser compute (including inference primitives) — built beside the native Vulkan/GLSL engines, never instead of them. Use when a feature needs WebGPU rendering or compute in a browser context, a WGSL kernel for a web surface, a WebGPU proof run, or a ruling on whether a surface belongs on WebGPU at all. Covers the minimal zero-dependency stack shape (raw WebGPU + WGSL, no scene runtime, no bundler), dispatch and determinism contracts, CPU-twin proof, and the CDP headless proof harness. Trigger keywords: WebGPU, WGSL, navigator.gpu, compute shader web, browser GPU, playtest build, in-browser inference."
license: MIT
compatibility: >
  Requires a WebGPU-capable Chromium (for proof runs: the local
  Playwright Chromium or primo's Chromium) and Node 20+ for the
  zero-dependency CDP proof harness. No npm dependencies, no
  bundler, no build step.
metadata:
  family: webgpu-capability
  origin_lane: webgpu-capability-20261226
allowed-tools: Read Edit Bash
---

# WebGPU Capability — project surface

## Purpose

Give the project a WebGPU discipline equal to its Vulkan discipline,
for the surfaces WebGPU genuinely serves. The doctrine boundary is
the first rule and is not negotiable inside a task: **torogao and
lumen keep native Vulkan/GLSL rendering; WebGPU is a distribution,
review, and portable-compute surface beside them.** A request to
make WebGPU a shipped game's renderer, or to adopt a JS scene
runtime as the project web layer, is an user question — flag it,
do not build it.

The reference build is the project WebGPU kit
(`project-webgpu-kit`, hatch
`~/workspace/webgpu-capability-20261226/kit/`), authored under the
grill at hatch `~/workspace/webgpu-capability-20261226/GRILL.md`.
The project map (tools, paths, proof routes) is
[references/project-map.md](references/project-map.md); the full
contract set is [references/contracts.md](references/contracts.md).

## When WebGPU is the right surface

Use WebGPU when at least one holds, and name which:

1. The consumer is already in a **browser tab** (playtest,
   shared preview, zero-install demo).
2. The tool must run **where work is reviewed**, not where it is
   authored (in-browser inspection, maths checks, look previews).
3. **Portable compute** must run with no project install
   (reviewer's machine, borrowed GPU, CI).

If none holds, the work belongs on the native route (Vulkan
compute skills for lumen/torogao) or on CPU. "WebGPU is modern"
is not a surface decision.

## Workflow

1. **Place the surface first.** State which of the three grounds
   above applies, in the feature's contract. Record what stays
   native in the same breath.
2. **Bootstrap with a census.** Acquire adapter/device through
   the kit's bootstrap; capture the adapter census (vendor,
   architecture, features, key limits) as data. Every failure
   (no `navigator.gpu`, null adapter, device lost) is a named
   error with a next action — never a hang, never a silent blank.
3. **Write the dispatch contract** for every kernel: problem
   domain and units, workgroup shape and why, dispatch bound,
   buffer set with owners and layouts, determinism story, and
   the CPU twin it will be proven against.
4. **Author WGSL under the WGSL Tiger Style**
   (`dev-wgsl-tiger-style-apply-tiger-style` governs code form;
   this skill governs placement and proof).
5. **Prove against the CPU twin** over planted inputs under a
   stated tolerance — never a cross-device byte claim. Then run
   the CDP proof harness; a red surface fails by name.
6. **Present honestly.** Canvas presentation in headless
   contexts is not guaranteed (swapchain backing can fail where
   offscreen rendering works); the proof of record is the
   offscreen readback plus the in-page proof object. Never claim
   a visual from a run that only proved readback — caption the
   evidence class (readback / presented frame / finished).

## Operating rules

- **Zero-dependency is the default shape.** Raw WebGPU + WGSL
  ES modules, no framework, no bundler, no build step — the
  Directed Ocean lesson (census item 04). A dependency enters
  only with a named need the platform cannot meet, and the
  scene-runtime question (Three.js-class) is the user's, not
  the lane's.
- **Workgroup size is a contract, not a tuning knob.** State
  invocations against the device-queried limit; excess
  invocations return before any access.
- **Determinism is designed, not hoped for.** Kernels feeding a
  gated result are element-independent (element *i* depends only
  on input *i*) or fixed-order. Bare atomic float accumulation
  into a gated result is refused by name. Simulations step on a
  fixed timestep decoupled from frame rate.
- **Fallback is a contract, not a shrug.** Where a surface must
  serve non-WebGPU browsers, the fallback is a second
  implementation of the same maths with the same twin proof
  (Ocean's WebGL2 twin is the shape) — or the surface is
  WebGPU-only and says so in its contract. An unexamined
  "probably falls back" is a defect.
- **Asset gates travel with the surface.** glTF entering a web
  surface passes the pack's pre-write checks (schema, bounds,
  Y-up, metre scale, no missing buffers/textures) before loader
  code is written or changed.
- **Proof output is machine-readable.** Every WebGPU artefact
  ships an in-page proof object (per-surface PASS/FAIL +
  numbers) that the CDP harness can read cold. A demo that only
  *looks* right is unverified work.
- **Ponytail closes the report.** End the task report with what
  was skipped or not checked, in one or two lines (SK-0664
  discipline): surfaces not built, adapters not tested, and the
  risk the user must know.

## References

- [references/contracts.md](references/contracts.md) — dispatch,
  determinism, fallback, and proof contracts in full.
- [references/project-map.md](references/project-map.md) — kit home,
  proof routes, sibling skills, and the doctrine neighbours.
