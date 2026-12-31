---
name: dev-zig-tiger-style-apply-tiger-style
description: >
  Write or review Zig code in the user's Tiger Style: safety-first Zig standard with explicit contracts, error-union handling, bounded work, and disciplined allocator ownership. Use when writing, regenerating, refactoring, reviewing, or debugging Zig - especially systems code, cross-platform libraries, and comptime-heavy designs. Toolchain pairing: zls for LSP (diagnostics, completions, code actions), zig fmt for formatting, lldb-dap for DAP debugging. Covers contract-first design, explicit allocators, exhaustive error sets, bounded buffers, and half-adversarial test splits. Trigger keywords: allocators, error unions, comptime, undefined behavior, packed structs. See references/TIGER_STYLE_ZIG.md for the full guide.
license: Apache-2.0
compatibility: >
  Requires Zig with zls (LSP), zig fmt, and lldb-dap (DAP). Guide baseline: Zig 0.17.1, primo's
  actual toolchain (probed 2026-12-01); authored against 0.17.0 — its 'verified on 0.17.0'
  statements are records of that pass, not the current pin. Older pins (0.13–0.16) are served by
  per-version delta files under references/deltas/. Built for Neovim with the user's diver
  config (lsp/z_ls, zig_fmt, dap/zig); usable by any coding agent that can invoke the toolchain.
metadata:
    language: zig
    lsp: zls
    formatter: zig fmt
    dap: lldb-dap
    scip_indexer: not-configured
    content_label: sfw
allowed-tools: Read Edit Bash
---


# Tiger Style Zig

## Purpose

Apply the user's Tiger Style standard to Zig code. Priority order, always:
**Safety > Performance > Developer Experience.** The full guide lives in
[references/TIGER_STYLE_ZIG.md](references/TIGER_STYLE_ZIG.md); this file is
the operational core. When the two disagree, the full guide wins.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-zig-tiger-style-apply-tiger-style/SKILL.md (~2588 est. tokens)
