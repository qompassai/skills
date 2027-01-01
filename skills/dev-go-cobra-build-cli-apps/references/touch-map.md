# Touch map — dev-go-cobra-build-cli-apps

What this skill touches across the estate. Paths use $-variable form wherever a variable form exists and are machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - go
paths_read:
  - primo ~/.GH/Qompass/rose/go.mod (cobra v1.7.0 direct, go 1.27.0; read-only)
  - primo ~/.GH/Qompass/rose/cmd tree  (worked example tree and its *_test.go; read-only)
  - the module tree: go.mod
paths_written:
  - the module tree: cmd tree  (root + subcommand files)
  - the module tree: cmd tree *_test.go
  - the module tree: docs/ and completion output (generated)
processes_services:
  - the CLI under development, run locally for help/completion smokes only
sibling_skills:
  - dev-go-fullstack-build-apps (CLI shape and dispatch discipline composed)
  - dev-go-tiger-style-apply-tiger-style (code discipline and release gates)
  - dev-go-testing-write-tests (suite shape composed)
  - dev-go-bubbletea-build-tui-apps (fenced out: TUI)
external_services:
  - none (free/open toolchain only: go, Cobra, pflag)

provenance:
  generated_from: bundle text (author-written at authoring time)
  sources: SKILL.md, skill.yaml
  date: 2026-12-31
  verification: artefacts named in references verified firsthand on primo 2026-12-31 via hatch the hatch primo-ssh wrapper

dynamic_loading:
  default_surface: go toolchain, go vet, go test
  conditional:
    - completion/doc generation: loads when commands or flags change
