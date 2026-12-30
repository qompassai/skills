# Touch map — dev-rust-fullstack-build-apps

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - cargo
  - rustc
  - cargo-clippy
  - rustfmt
paths_read:
  - hatch ~/workspace/custom-skills/dev-rust-frameworks-choose/
  - the chosen framework work-on skill directory under hatch ~/workspace/custom-skills/
paths_written:
  - the target Cargo workspace (path named by the task brief)
processes_services:
  - the application under build, run locally for its headless test route only
sibling_skills:
  - dev-rust-frameworks-choose
  - dev-rust-axum-work-on
  - dev-rust-actix-work-on
  - dev-rust-rocket-work-on
  - dev-rust-poem-work-on
  - dev-rust-salvo-work-on
  - dev-rust-warp-work-on
  - dev-rust-leptos-work-on
  - dev-rust-dioxus-work-on
  - dev-rust-yew-work-on
  - dev-rust-sycamore-work-on
  - dev-rust-iced-work-on
  - dev-rust-egui-work-on
  - dev-rust-gpui-work-on
  - dev-rust-relm4-work-on
  - dev-rust-slint-work-on
  - dev-rust-tauri-work-on
  - dev-rust-loco-work-on
  - dev-rust-tiger-style-apply-tiger-style
  - dev-rust-testing-write-tests
  - dev-rust-tdd-drive-development
  - dev-rust-tokio-apply-async-patterns
external_services:
  - none required; crates.io only through the normal cargo dependency flow

provenance:
  generated_from: SKILL.md, skill.yaml (authored for this programme)
  date: 2026-12-29
  verification: self-reported by the authoring lane; spec gate run recorded in the programme record

dynamic_loading:
  default: cargo plus the one chosen framework work-on skill, dev-rust-testing-write-tests, dev-rust-tdd-drive-development
  on_condition: data tooling loads when the data layer is in scope; a second framework skill loads only for a genuine second surface (e.g. tauri shell + leptos frontend)
