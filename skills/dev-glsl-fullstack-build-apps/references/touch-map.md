# Touch map — dev-glsl-fullstack-build-apps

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
  - clang-format
paths_read:
  - $PROJECT shader sources (all stages) and host binding structs
  - the glsl-studies corpus, read-only, when a technique must be found
paths_written:
  - $PROJECT shader stage files, SPIR-V artifacts, and pipeline/binding host code
processes_services:
  - none named in the bundle text
sibling_skills:
  - dev-glsl-studies-reference-techniques (technique reference, composed)
  - dev-glsl-tiger-style-apply-tiger-style (shipped-shader standard, composed)
  - dev-glsl-testing-write-tests (test tier)
  - dev-glsl-tdd-drive-development (test-first cycles)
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
