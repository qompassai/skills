# Touch map — security-engagement-govern-run

Governs and runs an authorised security engagement (recon through reporting) against the user's own systems or a named target, under a hard written-authorisation gate; without authorisation it produces a plan only and tests nothing. Tooling is project tooling of record; web work goes through the project browser route, not the upstream agent-browser CLI.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - none
paths_read:
  - the engagement record (authorisation evidence, scope, RoE) — must exist and pass the gate before any active step
  - the named target systems, within the recorded scope only
paths_written:
  - project engagement records (identity, authorisation, scope, RoE, log, findings, excursions, close) per references/engagement-records.md — exact home fixed by the engagement, not by the bundle
  - executive summary and final report artefacts; evidence held under the project evidence-hold discipline
processes_services:
  - none fixed — target services are whatever the authorised engagement scope names, per engagement
sibling_skills:
  - ai-mcp-mcp-skill-over-mcp-async-operate-decepticon (SK-0035) — Decepticon operations compose with, and are never overridden by, this skill; they keep their own RoE discipline
  - agent-browser (SK-0605) — named only as the upstream dependency that was dropped in favour of the project browser route
external_services:
- undetermined: external_services — the target is named per engagement in its record; the bundle names no fixed external host

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill-card.md where present, references/ and bundled scripts/bin where present
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-10)
