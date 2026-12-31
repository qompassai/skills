---
name: dev-slang-tiger-style-apply-tiger-style
description: >
  Write or review Slang shader code (the shader-slang language, .slang) in
  the user's Tiger Style: safety-first standard with explicit capability
  contracts, bounded GPU work, and target-verified compilation. Use when
  writing, regenerating, refactoring, reviewing, or debugging Slang shaders,
  shader libraries and slangc build steps - especially code that must also
  ship as GLSL/SPIR-V, HLSL, Metal, or WGSL. Toolchain pairing: slangd for
  LSP, clang-format for formatting, slangc for compilation; no DAP is
  configured for Slang - shader debugging is host-side and tool-specific.
  Covers capability declarations ([require]) as compile-checked contracts,
  entry-point and stage discipline, bounds-checked buffer access, derivative
  and wave-op determinism, autodiff (IDifferentiable) boundaries,
  __target_switch hygiene, and half-adversarial test splits (compile-matrix
  plus negative shaders). Trigger keywords: slangc, slangd, capability,
  [require], IDifferentiable, target_switch, SV_DispatchThreadID, numthreads.
license: Apache-2.0
compatibility: >
  Requires a Slang release tree with slangc and slangd (Slang 2026.18.3) and clang-format.
  PRESENCE — VERIFIED 2026-12-25 (supersedes the 2026-12-01 absence correction): the pinned
  tree is installed on primo at /opt/slang-2026.18.3/, SHA-256 matched to the official
  release digest; slangc -v prints 2026.18.3 (no --version flag in this build). Not on PATH
  — invoke by full path. Built for Neovim with the user's diver config (lsp/slangd_ls).
metadata:
    language: slang
    lsp: slangd
    formatter: clang-format
    dap: not-configured
    scip_indexer: not-configured
    content_label: sfw
allowed-tools: Read Edit Bash
---


# Tiger Style Slang

## Purpose

Apply the user's Tiger Style standard to Slang shader code. Priority order,
always: **Safety > Performance > Developer Experience.** The full guide
lives in [references/TIGER_STYLE_SLANG.md](references/TIGER_STYLE_SLANG.md);
this file is the operational core, and the full guide wins on disagreement.
A shader's contract is unusual: it runs massively parallel, on a device
the author does not control, compiled by a toolchain the host chooses at
load time. The rules below keep that contract explicit.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-slang-tiger-style-apply-tiger-style/SKILL.md (~2004 est. tokens)
