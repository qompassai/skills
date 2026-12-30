# Touch map — dev-go-fullstack-build-apps

mcp_servers:
  - none (local toolchain skill)
mcp_tools:
  - none
binaries:
  - go (build, vet, test, run)
  - gofmt
  - gopls (LSP while editing)
  - delve (dlv; only when a failure needs a debugger — stated condition)
paths_read:
  - go.mod / go.work of the target module
  - the target app's existing layout, config, and migrations
paths_written:
  - cmd/<name>/main.go and internal/ packages of the target app
  - numbered migration SQL files in the target app's migrations home
  - *_test.go files beside the code they test
processes_services:
  - the built binary, run for the gate's smoke check and stopped after
sibling_skills:
  - dev-go-tiger-style-apply-tiger-style (code standard composed)
  - dev-go-testing-write-tests (test shape composed)
  - dev-go-tdd-drive-development (when the build is run test-first)
  - dev-tdd-run (agnostic TDD parent)
external_services:
  - none required; the module proxy only when a dependency is added with a named reason

provenance:
  generated_from: bundle text (author-written)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported (language-skills-programme-20261229)

dynamic_loading:
  default: go build / vet / test, gofmt, gopls
  on_condition: delve when a failure needs a debugger; migration or load tooling only for the layer being changed
