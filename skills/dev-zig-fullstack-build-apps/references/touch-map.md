# Touch map — dev-zig-fullstack-build-apps

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists and are machine-named (hatch / primo) where a
concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - zig (primo /usr/bin/zig, pinned 0.17.1, verified 2026-12-31)
  - zls (primo /usr/bin/zls, 0.17.1; editor/LSP work only, via the tiger-style pairing)
  - translate-c (the official package; CUDA chapter migration route only)
paths_read:
  - the target project's build.zig and build.zig.zon
  - primo $HOME/.GH/Qompass/Zig/build.zig and build.zig.zon (Qompass/Zig repo shape of record)
  - primo $HOME/.GH/Qompass/Zig/qudaz/build.zig, build.zig.zon, src/c.zig, test/, example/ (worked artefacts)
  - primo /opt/cuda/include/cuda.h (CUDA toolkit presence probe; toolkit of record on primo)
paths_written:
  - build.zig / build.zig.zon in the target project
  - test wiring (build steps) and example steps in the target project
  - zig-out/ and .zig-cache/ in the target project (build products)
processes_services:
  - primo heavy broker (primo $HOME/.local/share/pax/heavy-broker/run_brokered.sh) for heavy CUDA-linked gate builds
sibling_skills:
  - dev-zig-tiger-style-apply-tiger-style (style, contracts, allocator discipline, per-version deltas, the section-28 testing matrix — cited, never restated; its guide wins on any disagreement)
