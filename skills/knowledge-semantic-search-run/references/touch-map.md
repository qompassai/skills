# Touch map — knowledge-semantic-search-run

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - rg
paths_read:
  - $HOME/workspace/repo-review-20261206/REPORT.md (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - $HOME/workspace/custom-skills (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/txtai-build-20261206/RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/txtai-build-20261206/evidence/validation-results.json (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/txtai-build-20261206/index/skills-sfw (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/txtai-build-20261206/index/skills-sfw/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/txtai-build-20261206/venv/bin/python (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/txtai-spike-20261206/RECORD.md (machine: hatch or primo (mirror trees exist on both))
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: rg
      provisioned_by: flake
      flake_attrs: ripgrep
