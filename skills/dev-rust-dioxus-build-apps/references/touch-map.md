# Touch map — dev-rust-dioxus-build-apps

What this skill touches across the project. Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - cargo
  - rustup
  - dx (dioxus-cli)
  - cargo-xwin
  - adb
  - gradle (Android tooling under dx)
paths_read:
  - $PWD/Cargo.toml, Cargo.lock, rust-toolchain.toml (the app under construction)
  - $PWD/Dioxus.toml (the app under construction)
paths_written:
  - the app workspace: src/, tests/, target/ and the per-platform bundle output named in SKILL.md

processes_services:
  - the app's own dev/build/test processes, started and stopped by the gate runs
sibling_skills:
  - dev-rust-tiger-style-apply-tiger-style (the code standard)
  - dev-rust-fullstack-build-apps (general Rust app shape)
  - dev-rust-testing-write-tests (test idiom)
  - dev-rust-dioxus-work-on (framework day-to-day work)
  - dev-rust-tauri-build-apps (alternative when deep native mobile peripherals are required)
external_services:
  - none required; package installs use crates.io only

dynamic_loading:
  default: shell, editor, cargo, rustc, rustup
  on_condition: Android SDK/NDK tooling loads only for Android work; cargo-xwin only for the Windows-from-Linux route

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/framework-docs.md
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme
