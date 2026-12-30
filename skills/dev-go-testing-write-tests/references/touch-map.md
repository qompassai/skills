# Touch map — dev-go-testing-write-tests

mcp_servers:
  - none (local toolchain skill)
mcp_tools:
  - none
binaries:
  - go (test, vet, cover; -race, -bench, -fuzz modes)
  - gofmt
  - gopls (LSP while editing)
paths_read:
  - the Go packages under test and their existing *_test.go files
paths_written:
  - *_test.go files beside the code under test
  - testdata/ fixtures and fuzz seed corpora (testdata/fuzz/<FuzzX>/)
processes_services:
  - none (go test runs in-process; fuzz runs are bounded local processes, stopped at their -fuzztime)
sibling_skills:
  - dev-go-tiger-style-apply-tiger-style (code standard composed)
  - dev-tdd-run (agnostic method parent)
  - dev-go-tdd-drive-development (the test-first loop these tests serve)
  - dev-go-fullstack-build-apps (suites scaffolded with apps)
external_services:
  - none

provenance:
  generated_from: bundle text (author-written)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported (language-skills-programme-20261229)

dynamic_loading:
  default: go test / vet, gofmt, gopls
  on_condition: fuzz mode only for parsers/decoders/validators and untrusted-input surfaces; -race whenever the package has concurrency
