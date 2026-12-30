# Touch map — dev-glsl-redteam-attack-shaders

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists and are machine-named (hatch / primo) where a concrete
path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - glslangValidator
  - glslc
  - spirv-val
paths_read:
  - $PROJECT shader sources and contract headers under attack, host binding code
  - studied/third-party shader text, static reading only, never executed
paths_written:
  - attack records and minimal reproducing cases under the owning project's record home
processes_services:
  - the project's render harness, only on an isolated device or session, with a stated recovery plan for hang-class probes
sibling_skills:
  - security-redteam-hackerone-run (engagement discipline, composed)
  - security-engagement-govern-run (engagement discipline, composed)
  - security-source-first-audit-run (audit discipline, composed)
  - dev-glsl-tiger-style-apply-tiger-style (contract under attack)
  - dev-glsl-testing-write-tests (defensive test set the findings feed)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (authored with the bundle, language-skills-programme-20261229)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported at authoring; central spot-verification pending

dynamic_loading:
  default_surface: the shader toolchain binaries named above, loaded for the cell in progress
  on_condition: host-language build/test tooling loads only when the host tier is in scope; render/golden harnesses load only for visual gates, never for compile-only work
