# Touch map — dev-spirv-tiger-style-apply-tiger-style

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - glslangValidator
  - glslc
  - spirv-as
  - spirv-cross
  - spirv-dis
  - spirv-link
  - spirv-opt
  - spirv-val
paths_read:
  - $HOME/workspace/bin/primo-ssh (machine: hatch or primo (mirror trees exist on both))
  - /usr/bin/env (machine: unspecified in bundle text)
paths_written:
  - none named in the bundle text
processes_services:
  - none named in the bundle text
sibling_skills:
  - dev-cpp-vulkan-apply-tiger-style (SK-0100)
  - dev-glsl-tiger-style-apply-tiger-style (SK-0116)
  - dev-slang-tiger-style-apply-tiger-style (SK-0211)
  - dev-wgsl-tiger-style-apply-tiger-style (SK-0229)
external_services:
  - github.com

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/TIGER_STYLE_SPIRV.md, skill.yaml
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: glslangValidator
      provisioned_by: flake
      flake_attrs: glslang
    - binary: glslc
      provisioned_by: flake
      flake_attrs: shaderc
    - binary: spirv-as
      provisioned_by: flake
      flake_attrs: spirv-tools
    - binary: spirv-cross
      provisioned_by: flake
      flake_attrs: spirv-cross
    - binary: spirv-dis
      provisioned_by: flake
      flake_attrs: spirv-tools
    - binary: spirv-link
      provisioned_by: flake
      flake_attrs: spirv-tools
    - binary: spirv-opt
      provisioned_by: flake
      flake_attrs: spirv-tools
    - binary: spirv-val
      provisioned_by: flake
      flake_attrs: spirv-tools
