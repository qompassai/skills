# Bubble Tea — distilled framework docs

Source: Charm project documentation — Bubble Tea README and tutorials (github.com/charmbracelet/bubbletea), Lip Gloss, Bubbles, Wish (github.com/charmbracelet/wish), teatest package docs.
Version distilled: Bubble Tea v1 (v1.x) with Lip Gloss v1 and Wish. docs_version: bubbletea-v1 — a DELIBERATE pin: the v1 modules are deprecated upstream in favour of charm.land/bubbletea/v2 (different module paths; View() returns tea.View; KeyPressMsg replaces KeyMsg; declarative view fields replace tea.WithAltScreen()). This skill stays on v1 until a v2 re-distill; the pin and its consequence are taught in SKILL.md. teatest lives at github.com/charmbracelet/x/exp/teatest.

## Build system

- Plain Go modules; no code generation, no packaging tool. The artefact is the `go build` binary.
- Pure Go throughout the Charm core stack: cross-compilation is `GOOS`/`GOARCH` with `CGO_ENABLED=0`; no target C toolchain.

## Platform model

- The Elm architecture: `Init() Cmd`, `Update(msg) (Model, Cmd)`, `View() string`. The runtime owns the model; commands perform side effects and return messages.
- Runs anywhere a Go binary and a terminal meet: Windows console hosts, Linux terminals, SSH sessions. Rendering adapts to detected colour profile and size; `tea.WindowSizeMsg` drives layout.
- Program options of record (v1 API): `tea.WithAltScreen()`, `tea.WithMouseCellMotion()`, `tea.WithContext` for lifecycle. (v2 replaces these with declarative view fields — not taught here; see the version note.)
- Wish serves a Bubble Tea program as an SSH app: clients connect with any SSH client; the program runs server-side per session.

## Packaging

- One static binary per OS/architecture; distribution is a file copy (plus checksums). No installer, bundle or store form exists for a TUI.
- Android has no packaging form: a terminal emulator is not a Bubble Tea target.

## Signing

- No platform signing applies to a TUI binary. Windows SmartScreen reputation for unsigned executables is a distribution fact to state, not a build step; code signing, if a brief requires it, is user-side.
- The Wish form's trust anchor is its SSH host key — generated, stored and rotated as server configuration, never committed.

## Traps

- Side effects inside Update/View; stdout writes during a running program.
- Dependencies that require CGO silently ending the pure cross-compile story — the CGO_ENABLED=0 gate build is the detection.
- Terminal capability variance: colour profiles, mouse reporting, wide-rune width.
