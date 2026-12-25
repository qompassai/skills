# Touch map — dev-slang-tiger-style-apply-tiger-style

What this skill touches across the estate, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - bwd_diff
  - fwd_diff
  - glsl_460
  - init_options
  - int64_t
  - sm_5_1
  - sm_6_3
  - spirv_1_0
  - uint64_t
binaries:
  - uv
paths_read:
  - /opt/slang-2026.18.3/ (machine: primo; installed 2026-12-25, S4 cure — supersedes the $HOME/workspace/tools/slang-2026.18.3/ and $XDG_DATA_HOME/vulkan rows of the 2026-12-20 map)
paths_written:
  - $HOME/workspace/skill-library-audit-20261201/buildout/A-TS3.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/tools/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/tools/slang-2026.18.3/ (machine: hatch or primo (mirror trees exist on both))
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
external_services:
  - docs.shader-slang.org
  - github.com
  - shader-slang.org

provenance:
  generated_from: bundle text (text-extracted); skill was EXPLICIT tier in the 2026-12-20 census
  sources: SKILL.md, references/REFERENCE_AND_TOOLCHAIN.md, references/TIGER_STYLE_SLANG.md, skill.yaml
  date: 2026-12-20
  verification: distilled from the bundle's existing explicit reference enumeration; checked against it 2026-12-20

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: uv
      provisioned_by: flake
      flake_attrs: uv
