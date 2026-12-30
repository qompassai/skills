# Touch map — dev-rust-leptos-build-webapps

What this skill touches across the project. Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - cargo
  - rustup
  - cargo-leptos
  - cargo-xwin
  - cross
paths_read:
  - $PWD/Cargo.toml, Cargo.lock, rust-toolchain.toml (the app under construction)
  - $PWD/Cargo.toml [package.metadata.leptos] (the app under construction)
paths_written:
  - the app workspace: src/, tests/, target/ and the per-platform bundle output named in SKILL.md
  - target/site/ (the built site directory, deployed with the server binary)
processes_services:
  - the app's own dev/build/test processes, started and stopped by the gate runs
sibling_skills:
  - dev-rust-tiger-style-apply-tiger-style (the code standard)
  - dev-rust-fullstack-build-apps (general Rust app shape)
  - dev-rust-testing-write-tests (test idiom)
  - dev-rust-leptos-work-on (framework day-to-day work)
  - dev-rust-axum-work-on (the server backend)
  - dev-rust-tauri-build-apps / dev-rust-dioxus-build-apps (when a real Android app is required)
external_services:
  - none required; package installs use crates.io only

dynamic_loading:
  default: shell, editor, cargo, rustc, rustup
  on_condition: Browser end-to-end tooling loads only for end-to-end work; cargo-xwin only for the Windows server route

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/framework-docs.md
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme
