# Touch map — fleet-integrations-custody

Custodies third-party API integrations as standing credentials with a blast radius: inventory each integration in a register, answer the five custody questions per integration, and apply per-integration baselines for QuickBooks Online, Online Check Writer and Expensify. Secrets live in Key Vault — never in code, config files, spreadsheets, or a mailbox (auth class only is recorded here, never a credential value).

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - /opt/hatch/bin/quickbooks (machine: hatch) — the quickbooks connector CLI (Intuit's official MCP exposed through it); its per-tool scope status (`status --for-command <tool>`) is used as evidence for the register's scope column
paths_read:
  - templates/integration-register.md — the register artefact named in the bundle (one row per integration, reviewed quarterly); the bundle does not state which tree the filed register lives in, so its concrete home is undetermined beyond the template name
paths_written:
  - the filed integration register (one row per integration) and a written revocation runbook per integration — concrete paths undetermined for the same reason as the register's home, above
processes_services:
  - none — no daemon or service of its own; the integrations themselves are the remote services below
sibling_skills:
  - ai-mcp-mcp-skill-async-develop-bacchetta (SK-0006) — this skill is the companion to the bacchetta curriculum's Module 07
external_services:
  - QuickBooks Online / Intuit — OAuth 2.0 authorization-code flow, one coarse accounting scope (com.intuit.quickbooks.accounting), rotating 100-day refresh token held only in Key Vault via managed identity
  - Online Check Writer — money-movement service; integration shape and auth model are deliberately not asserted in the bundle and must be established from the vendor's documentation and contract before custody is filed
  - Expensify — partner API pattern is a shared partner secret (partnerUserID/partnerUserSecret class), held in Key Vault; whether the live use is the API, a card feed, or a QBO↔Expensify connector must be verified per deployment
  - Key Vault — the secret store of record for every integration credential (named generically in the bundle; no credential value appears in the bundle or in this map)

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md (no skill-card.md, skill.yaml, or references/ files in this bundle)
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-04)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
