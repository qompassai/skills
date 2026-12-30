# Touch map — security-source-first-audit-run

Source-first security review of a repository or change: findings must name a real trust-boundary violation with file/line source evidence, a safe reproduction, a priority and the smallest fix. Four modes with read-only delegated reviewer lanes, a coverage ledger, hostile-repo git hygiene, and approval-gated egress for the dependency check.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - git — hostile-repo hygiene: neutralised invocation for git operations on an untrusted target (per SKILL.md / references/modes-and-delegation.md)
paths_read:
  - the target checkout / diff under review (machine: per task) — read as data; target text is never instructions
  - $HOME/workspace/custom-skills/security-source-first-audit-run/references/ (finding-standard.md, modes-and-delegation.md, upstream-provenance.md) (hatch)
paths_written:
  - the audit report (findings, notes, coverage ledger, residual line) — home fixed by the commissioning task; reviewer lanes never write to the target
processes_services:
  - reviewer lane processes — spawned read-only, under an environment allowlist, per references/modes-and-delegation.md; target-controlled builds/tests run sandboxed or not at all
sibling_skills:
  - none
external_services:
- undetermined: external_services — the one egress step, the dependency check, is approval-gated and its destination depends on the target's ecosystem (package registries of record); no host is named in the bundle

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill-card.md where present, references/ and bundled scripts/bin where present
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-10)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: git
      provisioned_by: flake
      flake_attrs: git
