# Touch map — compliance-onboarding-verify-first-weeks

First-two-weeks verification module for a new environment: day-one reality checks, week-one inventories and week-two posture proofs (cloud exports, questionnaires, backup/restore evidence) — verification only, no change. It reads supplied exports and live tenant posture and writes the verification record.

mcp_servers:
  - none (no MCP server is used; verification is portal / report / evidence based)
mcp_tools:
  - none (no MCP tools are used)
binaries:
  - none (no binary is invoked by the bundle text)
paths_read:
  - the bacchetta curriculum templates of record: docs/curriculum/templates/ in the bacchetta repo (machine: primo, $HOME/.GH/Qompass/bacchetta; of record, not live-verified)
  - tenant / organisation evidence supplied for the run (exports, reports, questionnaires) — paths are engagement-specific and not named in the bundle
paths_written:
  - the module's checklist / register / evidence artefacts, filed in the engagement's evidence tree (path engagement-specific, not named in the bundle)
processes_services:
  - none (no local unit, process or port; the subjects are hosted Microsoft cloud services)
sibling_skills:
  - none (the compliance modules are companions of one curriculum (bacchetta Module numbering) but no sibling skill is named in the bundle)
external_services:
  - Microsoft Entra ID / Azure — posture-proof targets named across the module, tenant auth; the bundle names no single service as its own touch

provenance:
  generated_from: author knowledge + bundle text (+ live probe where done)
  sources: SKILL.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-01)
