# Touch map — crypto-pq-migrate-audit

Post-quantum migration audit skill: it inventories cryptographic usage in a target codebase/project as schema-validated findings and a CycloneDX CBOM, scores them against the project threat profile, and produces a remediation plan. Its carried Node helpers are audited foreign tooling that this skill does NOT execute — running one needs a separate named authorization.

mcp_servers:
  - none (no MCP server is used)
mcp_tools:
  - none (no MCP tools are used)
binaries:
  - node — only under a separate named run authorization: references/helpers/*.cjs (scan-crypto, merge-findings, validate-findings, validate-coverage-ledger, apply-threat-profile, apply-verification, export-cbom, pqm-lib) are dependency-free Node helpers, not executed as part of following this skill
paths_read:
  - the named audit target: code, dependencies and infrastructure definitions (machine: undetermined — the commissioned target; secret-bearing files are skipped by design)
  - references/pq-migration-phases.md and references/helpers/{crypto-patterns.json,findings-schema.json} in this bundle (machine: hatch)
paths_written:
  - the audit's findings records, CBOM export, threat-profile scoring, remediation plan and coverage ledger — destination is the commissioned audit's record, no fixed path in the bundle
processes_services:
  - none (no unit, process or port)
sibling_skills:
  - signet-tooling-develop (SK-0530) — signet is the project PQ construction cross-referenced in the bundle
external_services:
  - none (no external service is called by the audit mechanics; algorithm facts are verified against primary sources (FIPS 203/204/205, RFCs) as reading matter)

provenance:
  generated_from: author knowledge + bundle text (+ live probe where done)
  sources: SKILL.md, skill-card.md, references/pq-migration-phases.md, references/upstream-provenance.md, references/helpers/
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-01)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: node
      provisioned_by: flake
      flake_attrs: nodejs
