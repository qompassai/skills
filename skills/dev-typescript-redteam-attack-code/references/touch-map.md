# Touch map — dev-typescript-redteam-attack-code

What this skill touches across the project, in the exemplar's shape.
Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - node
  - pnpm
  - vitest
  - playwright
paths_read:
  - the target app's source tree, package.json and lockfile (in the isolated seat)
paths_written:
  - the red-team test suite inside the target seat; the findings report in the lane record
processes_services:
  - the target app run only inside the isolated seat, against fixtures and a throwaway database
sibling_skills:
  - security-engagement-govern-run (engagement governance and authorisation bounds)
  - security-wstg-run-checklist (web testing checklist the surface map is checked against)
  - security-asvs-commission-review (verification standard findings are stated against)
  - security-source-first-audit-run (source-first audit method for the surface map)
  - dev-typescript-tiger-style-apply-tiger-style (the standard cure classes are written to)
  - dev-typescript-testing-write-tests (harness idiom for attack cases)
external_services:
  - none; targets are own code in an isolated seat, never a live third-party service

dynamic_loading:
  default: shell, editor, vitest, pnpm audit
  on_condition: Playwright browser tooling loads when a DOM/XSS or session surface is attacked; dependency tooling loads for the supply-chain leg

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/threat-model.md
  date: 2026-12-29
  verification: self-reported at authoring; central resolution check by the programme
