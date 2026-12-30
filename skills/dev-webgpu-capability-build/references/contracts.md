# WebGPU contracts — dispatch, determinism, fallback, proof

The contract set for project WebGPU work. The Vulkan compute
skills (`dev-vulkan-lumen-compute-simulation`,
`dev-vulkan-torogao-compute-simulation`) carry the same discipline
for the native route; where the two families describe the same
idea, the wording here is the web surface's own.

## 1. Bootstrap contract

- Adapter and device are acquired in exactly one place (the kit
  bootstrap). Callers receive either a device plus an adapter
  census, or a named error: `no-webgpu` (API absent),
  `no-adapter` (request returned null), `device-lost` (with the
  loss reason when the platform provides one).
- The adapter census (info, features, limits that the feature
  contracts against) is data, captured at bootstrap and carried
  with the proof output. A run that cannot name its adapter is
  not a proof run.
- Feature requests are explicit: a kernel or pipeline names the
  optional features it requires; bootstrap refuses by name when
  the adapter lacks one. No silent downgrade of a gated result.

## 2. Dispatch contract

Every kernel answers, in its contract comment or feature record:

- problem domain and units (particles, texels, matrix elements);
- workgroup shape (x·y·z, total invocations) and why that shape;
- dispatch bound in problem units, and the guard by which excess
  invocations return before any access;
- buffer set: each buffer's owner, usage, and layout; host-side
  struct mirrors WGSL field-for-field (offsets in a comment);
- synchronisation partners (which pass reads what this pass
  writes, within the same submission or across submissions);
- failure behaviour (validation errors are surfaced via error
  scopes during development; a shipped surface handles device
  loss by the bootstrap contract, not by freezing);
- the CPU twin it was proven against, and the tolerance.

## 3. Determinism contract

- A kernel feeding a gated result is element-independent
  (element *i* is a function of input *i* and named uniforms
  only) or uses a fixed-order pattern (fixed fan-in tree,
  host-generated tables). This is the project determinism law,
  rprojectd for WGSL.
- Atomics are a named exception: any atomic in a kernel is
  listed in its contract with its contention bound and its
  determinism story. An unlisted atomic is a review failure.
  Bare atomic float accumulation into a gated result is refused.
- Simulations step on a fixed timestep. A step count that
  depends on wall-clock is a defect. Ping-pong (double-buffered)
  state is the default for iterative kernels.
- Cross-device claims are tolerance claims, never byte claims:
  f32 rounding order differs across adapters, so twins compare
  under a stated absolute/relative tolerance, and the tolerance
  is part of the contract.

## 4. Fallback contract

- A surface is either **WebGPU-only** (contract says so; the
  no-adapter error is its documented behaviour) or **twinned**:
  a second implementation of the same maths for the fallback
  backend (WebGL2 is the census-proven shape), held to the same
  CPU-twin proof.
- The fallback is never a different, weaker maths that happens
  to look similar. If the twin cannot be held to the same proof,
  the surface is WebGPU-only until it can.

## 5. Proof contract

- Every artefact carries an in-page proof object:
  `window.__proof = { adapter, surfaces: { <name>: { pass,
  numbers… } }, done }`. The CDP harness
  (`kit/verify/cdp-proof.mjs`) reads it cold; exit code follows
  the worst surface.
- Render proof is offscreen-first: render the scene to a
  texture, read back, and assert the pixel population the
  contract names. Canvas presentation is demonstrated where the
  context supports it and captioned as its own evidence class;
  a headless swapchain failure does not fail a readback proof,
  and a readback proof is never described as a presented frame.
- Compute proof is twin-first: planted inputs, CPU reference in
  the page or the harness, stated tolerance, both wall times
  reported as measurements.
- Static proof is browser-free: `verify/selfcheck.mjs` resolves
  the module graph, refuses external URLs (zero-dependency is
  checkable, not aspirational), and sanity-checks WGSL sources.
