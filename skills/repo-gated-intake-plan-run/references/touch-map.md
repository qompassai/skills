# Touch map — repo-gated-intake-plan-run

README-first, scan-and-plan-only intake for a target repository: bundled python scripts map structure and extract/classify documented commands, project gates (licence evidence, SHA-256 manifest, model-artefact gate, §3 flags) are applied, and the output is a lane-brief-shaped plan. It never installs, downloads, or executes the target's commands.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - python3 — runs the bundled scripts/scan_repo.py (structural pass) and scripts/extract_commands.py (documented-command inventory)
paths_read:
  - the target repository tree (machine: per intake; README first, then primary files and signal directories per references/scan-rules.md)
  - $HOME/workspace/custom-skills/repo-gated-intake-plan-run/references/ (scan-rules.md, project-gates.md, upstream-provenance.md) (hatch)
paths_written:
  - the intake plan (lane-brief shape: structure summary, command inventory, gate results, risk/ambiguity list) — exact home fixed by the commissioning task, not by the bundle
  - a SHA-256 hash manifest over the intake tree, carried in or named by the plan
processes_services:
  - none
sibling_skills:
  - models-gate-run (SK-0504) — model artefacts found in the tree are routed to the project model gate (gguf-radar / model_gate.py class) before any load, per references/project-gates.md
external_services:
  - none used at run time — scanning is local and read-only; upstream provenance only: github.com/lllllllama/rigorpilot-skills (source of record, not contacted by a run)

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill-card.md where present, references/ and bundled scripts/bin where present
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-10)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3
