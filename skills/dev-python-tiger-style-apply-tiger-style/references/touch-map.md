# Touch map — dev-python-tiger-style-apply-tiger-style

Tiger Style authoring/review guide for Python: contract-first, bounded, safety-first code work in the user's project tree, using the Python toolchain named in the bundle.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - python3 — Python 3, runs the code under work
  - ruff — LSP (lint diagnostics, code actions) and ruff-format formatting (bundle frontmatter)
  - debugpy — DAP debugging (bundle frontmatter)
paths_read:
  - $HOME/workspace/custom-skills/dev-python-tiger-style-apply-tiger-style/SKILL.md and references/ (machine: hatch) — the skill bundle itself, read to apply the guide
  - the working project's Python source files (machine: hatch or primo — wherever the agent is invoked; no fixed project path is named in the bundle)
paths_written:
  - the working project's Python source files (machine: hatch or primo — wherever the agent is invoked; no fixed project path is named in the bundle)
processes_services:
  - ruff language-server process and debugpy debug-adapter process, as configured in the user's diver config (lsp/ruff, formatters/ruff, lua/dap/python)
sibling_skills:
  - none
external_services:
  - none — no external service is called; documentation/source URLs in the references are reading matter only

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md + skill.yaml + references/ of the bundle (read on hatch); subject knowledge of the named toolchain/platform; no live primo probe in this batch
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-03)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3
    - binary: ruff
      provisioned_by: flake
      flake_attrs: ruff
    - binary: debugpy
      provisioned_by: flake
      flake_attrs: python3Packages.debugpy
      note: may be module-only (python3 -m debugpy); bin check decides
