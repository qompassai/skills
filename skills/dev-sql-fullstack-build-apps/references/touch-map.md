# Touch map — dev-sql-fullstack-build-apps

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - psql
  - pg_prove
  - sqruff
  - postgres-language-server
paths_read:
  - migrations/, schema/, queries/, roles/ of the target project
paths_written:
  - migrations/, schema/, queries/, roles/, tests/ of the target project
processes_services:
  - PostgreSQL 18 (17 supported) — house dialect and reference runtime
sibling_skills:
  - data-postgresql-operate (composed — safe live change, restore drills)
  - data-postgresql-provision-read-role (composed — SELECT-only readers)
  - dev-sql-tiger-style-apply-tiger-style (composed — code standard)
  - dev-sql-testing-write-tests (tests wired from day one)
  - dev-sql-tdd-drive-development (schema-first cycles)
external_services:
  - none (password store on primo holds role credentials; never a service call from this skill)

Dynamic loading: default surface is psql plus the project SQL files.
data-postgresql-operate loads for backup/restore/live-change work;
data-postgresql-provision-read-role loads for reader provisioning or
audit; the Tiger Style full guide loads for complete schema/query review.

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported (programme gate run by the authoring lane)
