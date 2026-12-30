# Touch map — dev-lua-luarocks-upload-packages

Publishes the user's rocks to LuaRocks: pack on primo, upload via the bundle's own bin/upload.py (moonrocks two-step), and verify the public listing — gated on a standalone test pass on primo first.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - upload.py — $HOME/workspace/custom-skills/dev-lua-luarocks-upload-packages/bin/upload.py (machine: hatch) — the bundle's upload CLI, invoked as `bin/upload.py <rockspec> <src.rock>`
  - luarocks — on primo — invoked for pack/make in the repo-root layout per the bundle workflow
  - nvim — on primo — the gate requires every declared module required in bare `nvim -u NONE` (bundle workflow step 1)
paths_read:
  - the rock's repo tree and rockspecs on primo (repo-root layout; concrete repo path named by the publish act, not the bundle)
  - $HOME/luarocks-gate2/gate.sh (machine: primo) — the gate pattern the bundle points at
paths_written:
  - packed .src.rock files and rockspecs prepared for upload (in the primo repo/scratch tree of the publish act)
processes_services:
  - none — no long-running service; uploads are one-shot HTTPS posts
sibling_skills:
  - dev-lua-luarocks-manage-lifecycle (SK-0138)
external_services:
  - luarocks.org upload API (moonrocks protocol, POST /api/1/<key>/upload) — auth: the stored API-key credential via the custom.legacy-luarocks connector / the bundle's dynamic-credentials surrogate helpers; the raw key is never handled in chat (bundle Auth section)

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md + bin/upload.py of the bundle (read on hatch); the bundle's own 2026-12-01 live-probe note for the credential identifier
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-03)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: upload.py
      provisioned_by: host
      note: project script
    - binary: luarocks
      provisioned_by: flake
      flake_attrs: luarocks
    - binary: nvim
      provisioned_by: flake
      flake_attrs: neovim
