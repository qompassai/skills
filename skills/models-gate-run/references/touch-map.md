# Touch map — models-gate-run

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - scan_model_artifact
binaries:
  - model_gate.py
  - python3
paths_read:
  - /opt/model-gate/bin/model_gate.py (machine: primo)
  - /opt/model-gate/specs/agent-card.json (machine: primo)
paths_written:
  - $HOME/workspace/model-gate-parquet-20261208/RECORD.md (machine: hatch or primo (mirror trees exist on both))
  - /opt/model-gate/specs/ (machine: primo)
processes_services:
  - none named in the bundle text
sibling_skills:
  - ai-mcp-mcp-skill-over-mcp-async-drive-fathom (SK-0024)
  - models-gguf-radar-scan (SK-0505)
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
    - binary: model_gate.py
      provisioned_by: host
      note: project gate script
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3
