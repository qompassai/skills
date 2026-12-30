---
name: dev-d-tiger-style-apply-tiger-style
description: "DRAFT — Write or review D code in the user's Tiger Style: safety-first D standard with explicit contracts, @safe discipline, bounded work, and disciplined ownership. Use when writing, regenerating, refactoring, or reviewing D — especially dub/LDC projects and editor tooling code. See references/TIGER_STYLE_D.md for the full guide. DRAFT status: census facts verified 2026-10-26 (see the guide's toolchain section); the skill graduates when the primo per-file gates and a first full project pass land."
license: Apache-2.0
compatibility: >
  Requires the D toolchain with LDC (ldc2) as the project reference compiler and dub for builds; serve-d (LSP), dfmt (formatting), D-Scanner (linting), and lldb-dap (DAP) where installed - a missing tool is reported, never silently skipped (see the guide). DRAFT status as stated in the description.
metadata:
    language: d
    lsp: serve-d
    formatter: dfmt
    dap: lldb-dap
    scip_indexer: not-configured
    content_label: sfw
allowed-tools: Read Edit Bash
---


# Tiger Style D (DRAFT)

## Purpose

Apply the user's Tiger Style standard to D code. Priority order, always:
**Safety > Performance > Developer Experience.** The full guide lives in
[references/TIGER_STYLE_D.md](references/TIGER_STYLE_D.md); this file
is the operational core. When the two disagree, the full guide wins.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-d-tiger-style-apply-tiger-style/SKILL.md (~1967 est. tokens)
- references/TIGER_STYLE_D.md — 6253 bytes
- skill.yaml — 718 bytes
