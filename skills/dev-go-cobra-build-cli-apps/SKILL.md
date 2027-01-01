---
name: dev-go-cobra-build-cli-apps
description: >-
  Build and test a Cobra command tree in Go the estate way: root and subcommands as thin dispatch over testable domain functions, RunE everywhere with errors returned never swallowed, args validators and bounded flags at the boundary, generated shell completion and docs, and tests through SetArgs/SetOut/SetErr buffers. Grounded on rose's cmd tree. Viper config layering is fenced out. Use when building or extending a Cobra CLI. Trigger keywords: Cobra, cobra.Command, RunE, PersistentPreRunE, spf13, Go CLI, shell completion.
license: MIT
compatibility: >
  Requires a Go module using the spf13 cobra package (v1.7.0 in rose's go.mod, go 1.27.0) and the go toolchain. No viper.
metadata:
  origin_lane: skills-gap-audit-20261231
  content_label: sfw
---

# Cobra — build Go CLI apps on rose's command-tree discipline

One job: build and test a Cobra command tree the estate way. `dev-go-fullstack-build-apps` owns CLI shape in stdlib idiom (subcommands dispatching to testable `run` functions); this skill starts where that stops. Worked example of record: rose, primo `~/.GH/Qompass/rose/` (the cmd package) — `the spf13 cobra package v1.7.0` is a direct requirement in primo `~/.GH/Qompass/rose/go.mod` (module `the rose Go module`, `go 1.27.0`) and the `cmd tree ` tree imports Cobra across its command files and tests.

## Procedure

1. **Root command as thin dispatch.** One root `cobra.Command` (Use, Short, Long, `SilenceUsage`/`SilenceErrors` set deliberately, version wired). Subcommands live one per file under the `cmd` package, each a thin wrapper that parses/validates, then calls a testable domain function — the fullstack skill's dispatch discipline, preserved, not replaced.
2. **`RunE` everywhere.** Every command uses `RunE` and returns its error; `Run` (which cannot return an error) is forbidden. `main` prints the returned error once and exits non-zero. Errors are never swallowed, logged-and-continued, or turned into a success exit.
3. **Flags with bounds at the boundary.** Persistent flags only for values every subcommand truly shares; everything else is a local flag. Validate flag values in `PreRunE`/args validation before any work: ranges, required combinations, file existence. Flag names, shorthands and defaults follow the tree's existing conventions.
4. **Args validators on every command.** `cobra.NoArgs`, `ExactArgs(n)`, `MinimumNArgs`, or a composed custom validator — never an unvalidated `Args: nil` on a command that takes arguments.
5. **Completion and docs as generated artefacts.** Register flag completion (`RegisterFlagCompletionFunc`) for flags whose values come from a finite or discoverable set. Generate shell completion (`GenBashCompletionV2`/`GenZshCompletion`/fish/PowerShell) and docs/man pages from the tree; generated output is regenerated, never hand-edited.
6. **Test through the tree.** Tests set `SetArgs`, `SetOut`, `SetErr` on the root command, execute, and assert on output buffers and the returned error — the pattern rose's own cmd-package test files use. Domain functions also get plain unit tests without Cobra in the loop.

## Fence — no viper

Config-file layering via viper is OUT. Rose's `go.mod` carries `the spf13 pflag package` only as Cobra's dependency and no viper; no estate artefact uses viper. Configuration here is flags + environment, validated at the boundary. A brief that asks for viper stops and is escalated; it is not added speculatively.

## Dynamic tool loading

Minimal default: `go` toolchain, `go vet`, the project's test runner. Loads on stated conditions only: completion/doc generation when the tree's commands or flags change; `govulncheck` at release gates via `dev-go-tiger-style-apply-tiger-style`.

## Gate

- `go build ./...` and `go vet ./...` — clean.
- `go test` on the cmd package — tree tests pass, including error-path tests asserting non-nil returned errors.
- `<binary> --help` and each subcommand's `--help` — smoke: help renders, no panic.
- `<binary> completion bash` (and each shipped shell) — generates without error.
- Invalid-input smoke: a bad arg count and an out-of-range flag each fail with a clear error and a non-zero exit.

## Pitfalls

- **`Run` instead of `RunE`** — errors vanish and the exit code lies. Catch: gate's error-path tests.
- **Logic inside the command body** — untestable without executing the tree. Catch: step 1's thin-dispatch rule; domain tests need no Cobra.
- **Persistent flags as a junk drawer** — every subcommand inherits flags it ignores. Catch: step 3's shared-only test.
- **Hand-edited generated completion/docs** — the next regeneration silently reverts them. Catch: step 5.
- **Adding viper because Cobra pairs with it upstream** — no estate artefact uses it. Catch: the fence above.

## Guardrails

- Preconditions: a Go module and a command tree to build or extend, with the command set named or explicitly assumed on the record
- Forbidden: `Run` in place of `RunE`; swallowing a returned error; viper or any config-file layering; hand-editing generated completion/docs; CLI *design* theory (fullstack owns CLI shape); TUI work (Bubble Tea's skill owns it)
- Stop conditions: any gate step fails — the CLI does not count until the full gate passes
- Owner-escalation acts: a request for viper/config layering, or a new external dependency the brief never gave — named and escalated

## Outputs

- Artefacts: the Cobra command tree (root + one file per subcommand), generated completion and docs, and tree tests plus domain unit tests
- Homes: the Go module under work (the cmd package tree, `main` entry)
- Formats: `RunE` commands with validators and bounded flags; errors returned to `main`, printed once, non-zero exit
- Verification: the full gate above, reported from real runs
- Failure output: the failing gate step and its output; a command without an error-path test is reported as untested, not covered
