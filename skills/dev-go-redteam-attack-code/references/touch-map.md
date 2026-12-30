# Touch map — dev-go-redteam-attack-code

mcp_servers:
  - none (local toolchain skill)
mcp_tools:
  - none
binaries:
  - go (test with -race and -fuzz, build, vet)
  - gofmt
  - gopls (LSP while editing)
  - delve (dlv; only when a crash needs debugger inspection — stated condition)
paths_read:
  - the named target's source tree and go.mod (source-first review)
  - the engagement record naming target, authorisation, and window
paths_written:
  - the attack harness module, outside the target tree
  - the engagement record: per-case results, reproducers, dispositions
processes_services:
  - a local or staging instance of the target, started for attacks and stopped after
  - bounded load/exhaustion runs only, at the counts written in the harness
sibling_skills:
  - security-engagement-govern-run (engagement bounds composed)
  - security-source-first-audit-run (source-first review composed)
  - security-wstg-run-checklist (web-surface checklist where it applies)
  - security-redteam-hackerone-run (reporting shape where it applies)
  - dev-go-tiger-style-apply-tiger-style (fix standard)
  - dev-go-testing-write-tests (confirmed findings become permanent tests)
external_services:
  - none; attacks run against local/staging instances only

provenance:
  generated_from: bundle text (author-written)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported (language-skills-programme-20261229)

dynamic_loading:
  default: go test / vet, gofmt, gopls, source reading
  on_condition: delve when a crash needs inspection; fuzz mode for parser/decoder surfaces; load cases only at the bounds written in the harness
