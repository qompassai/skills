# Touch map — dev-sql-testing-write-tests

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - psql
  - pg_prove
  - sqruff
paths_read:
  - migrations/, schema/, queries/, roles/ of the target project
paths_written:
  - tests/ of the target project (pgTAP test files)
processes_services:
  - PostgreSQL 18 (17 supported) — throwaway test database only, never production
sibling_skills:
  - dev-sql-tiger-style-apply-tiger-style (contract questions: NULL, determinism, bounds)
  - dev-sql-fullstack-build-apps (the build shape these tests gate)
  - dev-sql-tdd-drive-development (test-first use of the same suite)
  - dev-sql-redteam-attack-data (loads only when a failure suggests a real attack path)
  - dev-tdd-run (agnostic parent method)
external_services:
  - none

Dynamic loading: default surface is pgTAP plus pg_prove. Tiger Style
loads on contract questions; the red-team skill loads only on a
failure that suggests a genuine attack path.

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported (programme gate run by the authoring lane)
