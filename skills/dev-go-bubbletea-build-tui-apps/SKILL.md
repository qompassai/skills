---
name: dev-go-bubbletea-build-tui-apps
description: >-
  Build a Bubble Tea terminal application in Go: the Elm-style
  model, update and view loop with Lip Gloss styling and Bubbles
  components, shipping as a single static binary for Windows,
  Linux x86_64 and Linux aarch64, plus Wish for serving the same
  app over SSH. States that Android is not an app form for a
  TUI. Covers pure-Go cross-compilation, terminal capability
  handling, and teatest-based tests. Use when scaffolding,
  extending, or packaging a Bubble Tea TUI. Trigger keywords:
  Bubble Tea, bubbletea, Lip Gloss, Bubbles, Wish SSH app, TUI,
  tea.Model, teatest.
license: MIT
compatibility: >
  Requires the Go toolchain at the version go.mod declares and the pinned Bubble Tea v2 line (charm.land/bubbletea/v2, lipgloss/v2, bubbles/v2 module paths — never @latest). Cross-compilation is pure Go (CGO_ENABLED=0) from any host; the Wish SSH-served form needs an SSH-reachable host. Android is not a target for a TUI.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# Bubble Tea — build Go terminal applications

One job: a Bubble Tea application — a terminal UI in Go built on the Elm architecture: a `Model`, an `Update(msg)` function, and a `View()` that returns a `tea.View` describing the screen, styled with Lip Gloss and assembled from Bubbles components. The platform story is the mirror image of the GUI frameworks: a TUI has no installer, no bundle and no signing — the artefact is **one static binary** dropped on the machine and run in its terminal, and because Bubble Tea is pure Go, cross-compilation is the plain Go kind (`GOOS`/`GOARCH`, `CGO_ENABLED=0`), with no target C toolchain. The honest cell is Android: a phone terminal emulator can run the Linux binary's cousin only inside that emulator's sandbox — that is not an Android app form, so this skill marks Android not-a-target and names the SSH route (Wish) as the way a phone reaches the app: the app runs on a server, the phone is an SSH client.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes | single static `.exe` | Runs in Windows Terminal / PowerShell / cmd via the console; ANSI and input handling follow the terminal, stated in release notes |
| Linux x86_64 | Yes | single static binary (`GOOS=linux GOARCH=amd64`) | Runs in any modern terminal emulator or over SSH |
| Linux aarch64 | Yes | single static binary (`GOOS=linux GOARCH=arm64`) | Same; pure-Go cross-compile from any host, no sysroot |
| Android | **No** | — | Not an app form. A terminal emulator (e.g. Termux-class) is a sandbox, not a target. The phone route is Wish: serve the app over SSH and connect from any SSH client |

## Scaffold

```sh
mkdir myapp && cd myapp && go mod init example.com/myapp
go get charm.land/bubbletea/v2@v2.4.2   # PINNED v2 line — see the version note below
go get charm.land/lipgloss/v2          # the /v2 module path IS the line pin; exact patch lands in go.mod/go.sum
go get charm.land/bubbles/v2           # only the components the brief uses; same /v2 path pin
go get github.com/charmbracelet/wish@latest        # only for the SSH-served form
```

Layout of record:

```
myapp/
  go.mod  go.sum
  main.go            # flag/env parsing, tea.NewProgram, error surface — thin
  internal/tui/
    model.go         # Model + Init
    update.go        # Update: one case per message family, bounded
    view.go          # View: pure render of the model, no I/O
    keys.go  styles.go
  internal/app/      # the work the TUI fronts for; no tea imports
  internal/tui/model_test.go   # teatest-driven
```

**Version note (pin):** this skill teaches the Bubble Tea **v2** line, pinned above (v2.4.2, 2026-12-29; re-distilled 2026-12-30, replacing the former deliberate v1 pin). v2 is a different module path (`charm.land/bubbletea/v2`) with load-bearing API changes from v1 (`View()` returns `tea.View`, not `string`; declarative view fields replace options such as `tea.WithAltScreen()`; `KeyPressMsg` replaces `KeyMsg`), so v1 code does not compile against v2 and the two lines are never mixed in one module. Never `go get ...@latest` the Charm core modules — that silently re-decides the version.

Message types are named and few; every external event (tick, network, file watch) arrives as a message produced by a `tea.Cmd`, never by goroutines mutating the model.

## Build, run and test loop

- Inner loop: `go run .`; the alternate screen is the default for full-screen apps (set the `AltScreen` field on the returned `tea.View`), with mouse reporting only where the brief needs it (the view's mouse-mode field).
- Debug without corrupting the render: log to a file (`tea.LogToFile`) — printing to stdout from inside a running program destroys the frame.
- Tests use `teatest`, the test helper shipped for the v2 line: drive the model with key messages (`tea.KeyPressMsg`), assert on the final render and on model state; golden renders are compared as strings, so a styling change is a visible diff.
- SSH form: `go run ./cmd/serve` (Wish) and connect with a real SSH client during development; host-key handling and auth are part of the app, tested like any other boundary.

Tests land with the code, in the same change, under the estate split — half validation, half adversarial (malformed input, oversized payloads, missing files, hostile paths, wrong-architecture artefacts). `references/framework-docs.md` distils the primary documentation this skill was built from; work from it when the network is down.

## Cross-compilation per platform

Pure Go is the whole story, and it is worth stating exactly because the GUI Go frameworks differ: Bubble Tea, Lip Gloss and Bubbles need no CGO, so cross-compilation is environment variables, not toolchains.

- **Linux x86_64:** `CGO_ENABLED=0 GOOS=linux GOARCH=amd64 go build -trimpath -o dist/myapp-linux-amd64 .`
- **Linux aarch64:** `CGO_ENABLED=0 GOOS=linux GOARCH=arm64 go build -trimpath -o dist/myapp-linux-arm64 .` — from any host, no sysroot, no cross compiler.
- **Windows:** `CGO_ENABLED=0 GOOS=windows GOARCH=amd64 go build -trimpath -o dist/myapp.exe .` — the binary expects a terminal with ANSI support (Windows Terminal is the reference); legacy console quirks are a documented limit, not a bug hunt.
- **Android:** no build. For phone access, deploy the Linux binary behind Wish: the server binary is the Linux artefact above, the phone runs an SSH client. Authentication (public-key allowlist), host keys and session limits are configured in the Wish server code and reviewed as a network boundary.
- If a dependency drags in CGO (some database drivers do), the pure-Go claim dies with it: check with `go list -deps` reasoning or `CGO_ENABLED=0 go build` in the gate — the gate build *is* the check. Prefer pure-Go drivers (modernc-class SQLite) where a store is needed.
- Terminal traps: colour profile detection (Lip Gloss degrades by terminal capability — test the no-colour and 256-colour renders); resize messages (`tea.WindowSizeMsg`) unhandled, leaving the layout stale; Unicode width (wide runes) breaking column math — use the width helpers, not `len`.

## Estate defaults

- Code standard: Tiger Style via the sibling tiger-style skill named in the touch map; ponytail — the smallest change that solves the problem, nothing speculative.
- Compose, do not restate, the language sibling family: the fullstack, testing, TDD and red-team skills for this language carry the general build, test and adversarial idiom.
- Tests are wired from day one, half validation / half adversarial. A layer or platform route with no tests is reported as untested, never as passing.
- Toolchains are pinned in the repo (lockfiles, SDK/toolchain pins, a Nix flake where the estate pins the toolchain); nothing is installed globally.
- Bounded work: every loop, retry, queue, payload and build-matrix entry carries a named maximum. Gate commands are bounded and report the numbers from the run that produced them.

## Gate

- `go vet ./...` and `go test ./...` green, including teatest render tests for the primary screen and one adversarial input sequence.
- All three artefacts build with `CGO_ENABLED=0` in the gate commands above; `file` reports PE32+ / ELF x86-64 / ELF aarch64 as claimed.
- The Linux x86_64 binary runs in a pty in the gate (scripted keys in, expected render out) or the run leg is reported UNTESTED with the reason.
- The Android cell is reported NOT A TARGET, with the Wish route named where phone access was in the brief.

## Pitfalls

- **I/O inside Update/View** — network calls or file reads in the render path freeze the UI and make the model untestable. Catch: side effects are `tea.Cmd` values; results return as messages.
- **Goroutines touching the model** — data races and impossible states. Catch: the program owns the model; everything else sends messages.
- **Printing for debug** — corrupts the frame and ships as a bug. Catch: `tea.LogToFile` or a log file, never stdout.
- **Unbounded tickers and queues** — a tick command with no stop condition, a list with no maximum. Catch: named bounds; quit paths tested (`ctrl+c` and `q` where the brief allows).
- **Assuming the terminal** — colour, mouse and Unicode support vary by terminal and by OS. Catch: capability-degraded renders are tested, and the supported-terminal statement ships in the release notes.

## Guardrails

- Preconditions: the platform table is settled first — which of Windows / Linux x86_64 / Linux aarch64 ship, and the Android cell marked not-a-target — and the model/update/view layout is laid out before features are added.
- Forbidden: packaging the TUI as an Android APK or wrapping a terminal emulator and calling it the app; side effects inside View or Update outside tea.Cmd values returning messages; logic placed in tea-importing files instead of internal/app; claiming an artefact that was not built in the gate.
- Stop conditions: go vet or go test fails, a claimed artefact does not build with CGO_ENABLED=0, or `file` does not match the claimed platform — the release stops at that line instead of being reported shipped.
- Owner-escalation acts: choosing the shipped platform set, supplying SSH host keys and allowlists for a Wish deployment, and accepting an UNTESTED run leg as a limitation are the Owner's acts; this skill builds inside the gates and names failures.

## Outputs

- Artefacts: the Bubble Tea application — model/update/view in separate files, logic in internal/app free of tea imports, teatest render tests — and the built artefacts per claimed platform (single static binaries), plus the gate report.
- Homes: the project tree; release artefacts in the project's release tree; the gate report in the calling lane's record.
- Formats: go vet and go test (teatest included), CGO_ENABLED=0 cross-builds per platform, `file` architecture checks, and a pty run of the Linux x86_64 binary (scripted keys in, expected render out) or the run leg reported UNTESTED with its reason.
- Verification: the Gate: vet and tests green including teatest for the primary screen and one adversarial input sequence, all claimed artefacts built and architecture-checked, the Android cell reported NOT A TARGET with the Wish route named where phone access was in the brief.
- Failure output: the failing line named with its output — a vet/test failure, a mismatched `file` result, an UNTESTED run leg with its reason — never a release described as shipped on partial evidence.
