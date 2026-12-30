# Touch map — dev-wgsl-redteam-attack-shaders

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - naga
  - cargo
paths_read:
  - shaders/ (the WGSL sources under attack)
  - references/threat-model.md (this skill's attack table)
paths_written:
  - findings records in the owning lane's record directory
processes_services:
  - none named in the bundle text
sibling_skills:
  - dev-wgsl-testing-write-tests
  - dev-wgsl-tdd-drive-development
  - dev-wgsl-fullstack-build-apps
  - dev-wgsl-tiger-style-apply-tiger-style
  - security-redteam-hackerone-run
  - security-engagement-govern-run
  - security-source-first-audit-run
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (authored for this skill)
  sources: SKILL.md, skill.yaml, references/threat-model.md
  date: 2026-12-29
  verification: self-reported at authoring; central resolution check pending

dynamic_loading:
  default: file read/write, shell, naga
  on_condition:
    - headless WebGPU run/capture tooling — for hostile-value and divergence runs on each claimed backend
    - security-* engagement skills — when the engagement extends beyond the shader tier
