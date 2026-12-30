# Touch map — dev-glsl-testing-write-tests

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
  - glsl_analyzer
paths_read:
  - $PROJECT shader sources, contract headers, golden scenes and golden images with their provenance records
paths_written:
  - $PROJECT shader test lists, golden images (named regeneration acts only), and binding tests with the host tests
processes_services:
  - none named in the bundle text
sibling_skills:
  - dev-glsl-tiger-style-apply-tiger-style (output contract under test, composed)
  - dev-glsl-fullstack-build-apps (stack the tests cover)
  - dev-glsl-tdd-drive-development (runs these tests test-first)
  - dev-glsl-redteam-attack-shaders (adversarial half, offensive side)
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
