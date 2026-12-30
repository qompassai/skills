# Touch map — dev-rust-ratatui-build-tui-apps

What this skill touches across the project. Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - cargo
  - rustup
  - cargo-xwin
  - cross
paths_read:
  - $PWD/Cargo.toml, Cargo.lock, rust-toolchain.toml (the app under construction)

paths_written:
  - the app workspace: src/, tests/, target/ and the per-platform bundle output named in SKILL.md

processes_services:
  - the app's own dev/build/test processes, started and stopped by the gate runs
sibling_skills:
  - dev-rust-tiger-style-apply-tiger-style (the code standard)
  - dev-rust-fullstack-build-apps (general Rust app shape)
  - dev-rust-testing-write-tests (test idiom)
  - dev-rust-ratatui-work-on (framework day-to-day work)
  - dev-rust-tauri-build-apps / dev-rust-dioxus-build-apps (when a real Android app is required)
external_services:
  - none required; package installs use crates.io only

dynamic_loading:
  default: shell, editor, cargo, rustc, rustup
  on_condition: cross and cargo-xwin load only for their cross routes; a pty harness only for the gate run

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/framework-docs.md
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme
