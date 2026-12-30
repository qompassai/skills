# Touch map — dev-sql-tdd-drive-development

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - psql
  - pg_prove
  - sqruff
paths_read:
  - migrations/, schema/ of the target project
paths_written:
  - migrations/ (the GREEN migration and its undo), tests/ (pgTAP files)
processes_services:
  - PostgreSQL 18 (17 supported) — throwaway database built from migrations
sibling_skills:
  - dev-tdd-run (agnostic parent — the loop this skill adapts)
  - dev-sql-testing-write-tests (suite shape)
  - dev-sql-tiger-style-apply-tiger-style (what the schema must guarantee)
  - dev-sql-fullstack-build-apps (the build shape cycles land in)
  - data-postgresql-operate (loads when GREEN touches a busy live table)
external_services:
  - none

Dynamic loading: default surface is pgTAP, pg_prove, psql, and the
migration files. The testing skill loads for suite shape;
data-postgresql-operate loads for busy live tables; Tiger Style
loads on contract rulings.

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported (programme gate run by the authoring lane)
