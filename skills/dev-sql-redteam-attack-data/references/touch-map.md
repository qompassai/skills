# Touch map — dev-sql-redteam-attack-data

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - psql
paths_read:
  - the engagement brief; catalog views (pg_roles, pg_policies, information_schema grants) of the named target only
paths_written:
  - the engagement record / findings report named in the brief
processes_services:
  - PostgreSQL 18 (17 supported) — named targets only, under the brief
sibling_skills:
  - security-engagement-govern-run (composed — engagement method)
  - security-wstg-run-checklist (composed — test checklist method)
  - security-redteam-hackerone-run (composed — reporting shape)
  - dev-sql-tiger-style-apply-tiger-style (the standard findings are measured against)
  - data-postgresql-provision-read-role (loads when a cure rebuilds a reader role)
  - dev-sql-fullstack-build-apps (cure handoff to the data-layer owner)
external_services:
  - none

Dynamic loading: default surface is psql plus catalog queries on the
named target. The engagement family loads for formal scoping/reporting;
the read-role and build skills load at cure handoff.

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/threat-model.md
  date: 2026-12-29
  verification: self-reported (programme gate run by the authoring lane)
