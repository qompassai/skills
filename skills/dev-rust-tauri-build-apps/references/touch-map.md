# Touch map — dev-rust-tauri-build-apps

What this skill touches across the project. Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - cargo
  - rustup
  - cargo-tauri (tauri-cli)
  - node
  - npm
  - cargo-xwin
  - cross
  - apksigner
  - gradle (generated Android project)
paths_read:
  - $PWD/Cargo.toml, Cargo.lock, rust-toolchain.toml (the app under construction)
  - $PWD/src-tauri/tauri.conf.json, src-tauri/capabilities/ (the app under construction)
paths_written:
  - the app workspace: src/, tests/, target/ and the per-platform bundle output named in SKILL.md
  - src-tauri/gen/android/ when the Android target is initialised
processes_services:
  - the app's own dev/build/test processes, started and stopped by the gate runs
sibling_skills:
  - dev-rust-tiger-style-apply-tiger-style (the code standard)
  - dev-rust-fullstack-build-apps (general Rust app shape)
  - dev-rust-testing-write-tests (test idiom)
  - dev-rust-tauri-work-on (framework day-to-day work)
external_services:
  - none required; package installs use crates.io only

dynamic_loading:
  default: shell, editor, cargo, rustc, rustup
  on_condition: Node loads only for a JS/TS frontend; Android SDK/NDK and cargo-xwin load only for their platform builds

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/framework-docs.md
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme
