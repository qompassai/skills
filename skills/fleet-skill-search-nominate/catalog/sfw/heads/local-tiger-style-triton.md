---
name: dev-triton-tiger-style-apply-tiger-style
description: >
  Write or review Triton kernels in the user's Tiger Style: safety-first Triton
  standard with explicit kernel contracts, bounded autotuning, and a PyTorch
  reference as the spec. Use when writing, regenerating, refactoring,
  reviewing, or debugging Triton (@triton.jit) kernels — especially local AI
  work on primo (RTX 4070 Laptop 8 GB + RTX A6000 eGPU): rose serving support
  kernels and SFT/training utilities. Toolchain pairing: host Python follows
  the Python guide; there is no dedicated LSP or DAP for the Triton DSL
  itself. Covers constexpr block-size contracts, pointer-dtype and masking
  discipline, named grid bounds, frozen production configs (autotune-at-import
  in a serving path is a defect), tl.dot precision flags stated per kernel,
  float-atomic determinism fences, and half-adversarial shape/dtype tests.
  Trigger keywords: Triton, @triton.jit, tl.dot, tl.atomic_add, autotune,
  constexpr, BLOCK, num_warps, fused kernel.
license: Apache-2.0
compatibility: >
  Requires PyTorch with a bundled Triton (on primo: torch 2.15.0 + triton 3.9.0, verified 2026-11-26) and an NVIDIA GPU. Triton and torch versions move together — a torch upgrade is a Triton upgrade and re-runs the parity suite. Host-side editing follows the Python guide's pairing (ruff, ruff-format, debugpy) in the user's diver config; kernel code has no LSP/DAP pairing and is gated by tests, not by the editor. Usable by any coding agent that can read the guide and invoke the toolchain.
metadata:
    language: triton
    lsp: ruff (host Python, per Python guide); none catalogued for the Triton DSL
    formatter: ruff-format (host Python, per Python guide)
    dap: debugpy (host Python only); none for device code
    scip_indexer: not-configured
    content_label: sfw
allowed-tools: Read Edit Bash
---


# Tiger Style Triton

## Purpose

Apply the user's Tiger Style standard to Triton kernels. Priority order, always:
**Safety > Performance > Developer Experience.** Triton code lives inside
Python: the host side inherits the Python guide
([dev-python-tiger-style-apply-tiger-style](../dev-python-tiger-style-apply-tiger-style/SKILL.md)) in full, and
device behaviour inherits the determinism and ownership discipline of the CUDA
guide ([dev-cuda-tiger-style-apply-tiger-style](../dev-cuda-tiger-style-apply-tiger-style/SKILL.md)). This skill
governs what Triton itself changes. The full guide lives in
[references/TIGER_STYLE_TRITON.md](references/TIGER_STYLE_TRITON.md); this file
is the operational core. When the two disagree, the full guide wins.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-triton-tiger-style-apply-tiger-style/SKILL.md (~3182 est. tokens)
- references/TIGER_STYLE_TRITON.md — 39192 bytes
- skill.yaml — 1390 bytes
