# Touch map — dev-wgsl-testing-write-tests

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - naga
  - cargo
  - cargo-nextest
paths_read:
  - shaders/ (the WGSL sources under test)
paths_written:
  - tests/ (shader test suite in the app under test)
processes_services:
  - none named in the bundle text
sibling_skills:
  - dev-wgsl-tiger-style-apply-tiger-style
  - dev-wgsl-bevy-write-shaders
  - dev-wgsl-fullstack-build-apps
  - dev-tdd-run
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (authored for this skill)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported at authoring; central resolution check pending

dynamic_loading:
  default: file read/write, shell, naga, cargo test
  on_condition:
    - headless WebGPU capture tooling — only for golden-image generation and review
    - dev-wgsl-redteam-attack-shaders — when an adversarial case needs a full attack harness rather than a unit case
