---
name: dev-swift-tiger-style-apply-tiger-style
description: >
  Write or review Swift code in the user's Tiger Style: safety-first standard with
  explicit contracts, bounded work, and disciplined ownership - for Swift 6
  with complete strict concurrency. Use when writing, regenerating,
  refactoring, reviewing, or debugging Swift - especially SwiftPM packages,
  command-line tools, Linux services, and library code that must be correct
  without an Objective-C runtime. Toolchain pairing: sourcekit-lsp for LSP,
  swift-format for formatting, lldb-dap for DAP debugging. Covers
  contract-first design, Optional discipline (no force-unwrap or force-try on
  production paths), typed throws, value semantics vs ARC class ownership,
  actors and Sendable boundaries, bounded async work (task groups with caps,
  cancellation), SwiftPM pinning (Package.resolved), swiftly toolchain
  pinning, and half-adversarial test splits. Trigger keywords: Sendable,
  actor, MainActor, typed throws, force unwrap, Package.swift, swiftly,
  sourcekit-lsp, swift-format, ARC.
license: Apache-2.0
compatibility: >
  Requires a Swift 6.2 toolchain (swift.org / swiftly) with swift-format and sourcekit-lsp. Recorded house state: no Swift toolchain is installed on primo or the sandbox as of 2026-10-17 (probed: paru packages, SDK directories, login-shell commands all absent) - the guide's validation record states this plainly rather than claiming gates it did not run. Built for Neovim with the user's diver config (lsp/sourcekit-lsp); usable by any coding agent that can read the guide and invoke the toolchain where one exists.
metadata:
    language: swift
    lsp: sourcekit-lsp
    formatter: swift-format
    dap: lldb-dap
    scip_indexer: not-configured
    content_label: sfw
allowed-tools: Read Edit Bash
---


# Tiger Style Swift

## Purpose

Apply the user's Tiger Style standard to Swift. Priority order, always:
**Safety > Performance > Developer Experience.** The full guide lives in
[references/TIGER_STYLE_SWIFT.md](references/TIGER_STYLE_SWIFT.md); this
file is the operational core. When the two disagree, the full guide
wins. Swift's own design already leans this way — value semantics,
exhaustive checking, memory safety by default — and Swift 6 language
mode makes the concurrency contract machine-checked. The rules below
keep the parts the compiler cannot check (bounds, policy, intent) up
to the same standard as the parts it can.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-swift-tiger-style-apply-tiger-style/SKILL.md (~1926 est. tokens)
- references/PLATFORM_PERFORMANCE_SECURITY.md — 6194 bytes
- references/REFERENCE_MODULE.md — 4824 bytes
- references/TIGER_STYLE_SWIFT.md — 18150 bytes
- references/TOOLCHAIN_LAYOUT_SOURCES.md — 4713 bytes
- skill.yaml — 1497 bytes
