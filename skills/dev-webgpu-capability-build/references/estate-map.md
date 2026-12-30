# Project map — WebGPU capability

## Homes

- **This commission's home (hatch):**
  `~/workspace/webgpu-capability-20261226/` — `CENSUS.md`
  (directedgames packs), `GRILL.md` (intake + build list),
  `ACCOUNT.md` (execution + residuals), `kit/` (the build),
  `probe/` (feasibility probes the kit's harness grew from).
- **The kit:** `~/workspace/webgpu-capability-20261226/kit/`
  — `project-webgpu-kit`, zero-dependency ES modules:
  `webgpu.js` (bootstrap + census + compute/readback helpers),
  `shaders.js` (WGSL of record), `demo.html` / `demo.js`
  (three-surface proof page), `verify/cdp-proof.mjs`
  (headless Chromium proof harness), `verify/selfcheck.mjs`
  (browser-free static checks), `README.md`.
- **This skill:** `~/workspace/custom-skills/dev-webgpu-capability-build/`.

## Proof routes (verified 2026-12-26)

- Hatch Playwright Chromium (`~/.cache/ms-playwright/chromium-*/chrome-linux64/chrome`)
  with `--enable-unsafe-webgpu --enable-unsafe-swiftshader`
  yields a SwiftShader WebGPU adapter (`vendor=google`,
  `architecture=swiftshader`): compute and offscreen render
  proven via the CDP harness. Canvas swapchain presentation is
  **not** reliable in this headless context (shared-image
  backing fails) — proof of record is offscreen readback.
- Primo Chromium 159 (`/usr/bin/chromium`) exists; primo has
  Vulkan devices (Intel RPL-P, RTX 4070 Laptop, RTX A6000,
  llvmpipe per `vulkaninfo`). A hardware-adapter CDP proof run
  on primo is the kit harness's `--chrome` flag away; see
  ACCOUNT.md for whether it ran in this commission.
- `dump-dom` is **not** a proof route for async WebGPU pages
  (it snapshots before top-level-await module work settles);
  the CDP polling harness is.

## Sibling skills and neighbours

- `dev-wgsl-tiger-style-apply-tiger-style` — WGSL code form
  (governs how WGSL is written; this skill governs placement
  and proof).
- `dev-vulkan-lumen-compute-simulation` /
  `dev-vulkan-torogao-compute-simulation` — the native compute
  discipline this surface mirrors; when work could go either
  way, the surface decision in this skill's SKILL.md decides.
- `dev-minimal-change-apply` (SK-0664, ponytail) — minimal
  surface discipline; this build follows it (zero dependencies,
  no bundler, skips named in the grill).
- `ai-mcp-mcp-skill-over-mcp-async-operate-seahawk` — browser /
  GUI validation route when a presented-frame (finished-class)
  visual is genuinely required; headless readback never
  substitutes for it.

## Doctrine neighbours (do not cross silently)

- torogao / lumen native rendering: Vulkan/GLSL — unchanged.
- ComfyUI: barred for torogao work, independent of this surface.
- Three.js-class scene runtimes, workbench-class editors, and
  shipped-game web builds: user questions Q1–Q3 in the grill —
  flagged, never resolved inside a lane.
