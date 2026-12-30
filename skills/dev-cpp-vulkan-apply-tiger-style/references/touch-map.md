# Touch map — dev-cpp-vulkan-apply-tiger-style

Tiger Style standard for C++ (Vulkan): a writing/review discipline applied to C++ (Vulkan) code in a target project. It touches no MCP server; its only touches are the project's C++ (Vulkan) source files and the C++ (Vulkan) toolchain named in the bundle.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - glslangValidator — GLSL→SPIR-V compile gate of record for Vulkan shaders
  - spirv-val — SPIR-V validation gate of record
  - clang-format — formatter of record for the C++ sources (per the project C++ toolchain the bundle defers to)
paths_read:
  - the target project's working tree (machine: hatch or primo, wherever that project lives — no fixed path of record): C++ (Vulkan) source files under review
paths_written:
  - the target project's working tree (machine: hatch or primo, wherever that project lives — no fixed path of record): C++ (Vulkan) source files as written or edited under the standard
processes_services:
  - none
sibling_skills:
  - none
external_services:
  - none

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill-card.md (where present), references/ files in the bundle
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-02)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: glslangValidator
      provisioned_by: flake
      flake_attrs: glslang
    - binary: spirv-val
      provisioned_by: flake
      flake_attrs: spirv-tools
    - binary: clang-format
      provisioned_by: flake
      flake_attrs: clang-tools
