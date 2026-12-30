# Touch map — dev-go-tdd-drive-development

mcp_servers:
  - none (local toolchain skill)
mcp_tools:
  - none
binaries:
  - go (test with -run scoping, -count=1, -race)
  - gofmt
  - gopls (LSP while editing)
paths_read:
  - the lane brief or design record naming the agreed seams under test
  - the Go packages under change and their existing tests
paths_written:
  - *_test.go cases/tests, one per cycle, beside the code under test
  - the production Go code each GREEN step adds
processes_services:
  - none (go test runs in-process)
sibling_skills:
  - dev-tdd-run (method parent — governs the loop)
  - dev-go-testing-write-tests (test shape composed)
  - dev-go-tiger-style-apply-tiger-style (code standard composed)
  - dev-go-fullstack-build-apps (app shape the cycles build within)
external_services:
  - none

provenance:
  generated_from: bundle text (author-written)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported (language-skills-programme-20261229)

dynamic_loading:
  default: go test (scoped -run, then ./... -count=1), go vet, gofmt, gopls
  on_condition: -race whenever the cycle touches concurrency; fuzz seeding only via dev-go-testing-write-tests for untrusted-input surfaces
