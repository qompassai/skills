---
name: dev-spirv-tiger-style-apply-tiger-style
description: >
  Write or review SPIR-V build pipelines in the user's Tiger Style: safety-first
  standard treating SPIR-V as the project's frozen shader interchange artefact
  between authoring languages and consumers. Use when writing, regenerating,
  refactoring, reviewing, or debugging shader build steps, .spv artefacts, or
  shader provenance records - especially the deterministic, hashed shader
  builds the scene-spec pipeline (D-1397) freezes. Toolchain pairing:
  glslangValidator / glslc as front ends, spirv-val as the hard validation
  gate, spirv-opt with a named ordered pass list, spirv-cross for
  cross-compilation and reflection, spirv-dis / spirv-as for inspection.
  Covers provenance manifests (source hash, compiler + version, flags, target
  env), capability/extension declaration, reflection-verified interfaces,
  pinned bounded optimization, byte-identical rebuilds, and half-adversarial
  module tests. Trigger keywords: SPIR-V, spirv, spirv-val, spirv-opt,
  spirv-cross, spirv-dis, glslangValidator, glslc, target env.
license: Apache-2.0
compatibility: >
  Requires the Khronos SPIR-V toolchain (glslang, shaderc, SPIRV-Tools, SPIRV-Cross). Verified on primo 2026-11-26: Vulkan SDK 1.4.363.0 packages (glslang 16.6.0, shaderc 2026.4, SPIRV-Tools v2026.4, SPIRV-Cross 1.4.363.0) on PATH at /usr/bin. spirv-reflect is NOT installed on primo; reflection runs through SPIRV-Cross until that changes. Usable by any coding agent that can read the guide and invoke the toolchain.
metadata:
    language: spirv
    lsp: none (binary interchange format; authoring languages carry their own)
    formatter: none (never hand-format a binary; spirv-dis output is read-only)
    linter: spirv-val
    dap: not-configured
    scip_indexer: not-configured
    content_label: sfw
allowed-tools: Read Edit Bash
---


# Tiger Style SPIR-V

> **Cross-pointer:** Vulkan ray-query effects/bakes and Vulkan Video decode are housed in `dev-cpp-vulkan-apply-tiger-style` (landed 2026-12-01); this skill covers the SPIR-V interchange/build side only.

## Purpose

Apply the user's Tiger Style standard to SPIR-V: not a language you author,
but the frozen artefact every project shader passes through. Priority
order, always: **Safety > Performance > Developer Experience.** The
full guide lives in
[references/TIGER_STYLE_SPIRV.md](references/TIGER_STYLE_SPIRV.md);
this file is the operational core. When the two disagree, the full
guide wins. Authoring rules live in the source-language skills
(dev-glsl-tiger-style-apply-tiger-style, dev-slang-tiger-style-apply-tiger-style,
dev-wgsl-tiger-style-apply-tiger-style); consumption rules live in
dev-cpp-vulkan-apply-tiger-style. This skill governs the boundary: how a
compiled module is produced, proven, frozen, and handed over.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-spirv-tiger-style-apply-tiger-style/SKILL.md (~2436 est. tokens)
- references/TIGER_STYLE_SPIRV.md — 24740 bytes
- skill.yaml — 1552 bytes
