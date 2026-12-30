# Touch map — dev-wgsl-fullstack-build-apps

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - naga
  - cargo
  - wgsl-analyzer
paths_read:
  - $HOME/workspace/custom-skills/dev-wgsl-bevy-write-shaders/SKILL.md
  - $HOME/workspace/custom-skills/dev-wgsl-tiger-style-apply-tiger-style/SKILL.md
paths_written:
  - shaders/ (WGSL sources in the app under build)
  - tests/ (shader suite in the app under build)
processes_services:
  - none named in the bundle text
sibling_skills:
  - dev-wgsl-bevy-write-shaders
  - dev-wgsl-tiger-style-apply-tiger-style
  - dev-wgsl-testing-write-tests
  - dev-wgsl-redteam-attack-shaders
  - dev-tdd-run
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (authored for this skill)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported at authoring; central resolution check pending

dynamic_loading:
  default: file read/write, shell, naga
  on_condition:
    - wgsl-analyzer diagnostics — when editing in the editor context
    - browser/WebGPU capture — only for the visual-verification step
    - dev-wgsl-redteam-attack-shaders — only when the contract names hostile-input exposure
