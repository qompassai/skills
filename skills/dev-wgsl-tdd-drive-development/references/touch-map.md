# Touch map — dev-wgsl-tdd-drive-development

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - naga
  - cargo
paths_read:
  - shaders/ (the WGSL sources under development)
paths_written:
  - shaders/ (WGSL changes made under the cycle)
  - tests/ (the shader suite, per dev-wgsl-testing-write-tests)
processes_services:
  - none named in the bundle text
sibling_skills:
  - dev-tdd-run
  - dev-wgsl-testing-write-tests
  - dev-wgsl-tiger-style-apply-tiger-style
  - dev-wgsl-fullstack-build-apps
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
    - dev-wgsl-redteam-attack-shaders — when a cycle's adversarial half needs hostile-input evidence beyond a unit case
