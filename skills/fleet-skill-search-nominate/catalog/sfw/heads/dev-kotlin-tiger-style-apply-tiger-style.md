---
name: dev-kotlin-tiger-style-apply-tiger-style
description: "Write or review Kotlin code in the user's Tiger Style: safety-first Kotlin standard with explicit contracts, assertions, bounded work, and disciplined resource ownership. Use when writing, regenerating, refactoring, or reviewing Kotlin — especially Android apps, Kotlin Multiplatform shared logic, and JVM services. Toolchain pairing: Kotlin LSP (kotlin-lsp, JetBrains — currently Alpha; pin v263.6379.0) for LSP (diagnostics, completions, code actions), ktlint (pin 2.0.0) for formatting, detekt (pin 1.23.8) for static analysis, with the Kotlin compiler's warnings-as-errors as the load-bearing gate. See references/TIGER_STYLE_KOTLIN.md for the full guide."
compatibility: >
  Requires the Kotlin toolchain with the pinned set named in the skill: Kotlin LSP (kotlin-lsp, JetBrains, Alpha; pin v263.6379.0), ktlint (pin 2.0.0) as the single formatter with a committed .editorconfig, and detekt (pin 1.23.8), with the compiler's warnings-as-errors as the load-bearing gate. Targets are named as OS + CPU + runtime/ABI + SDK; the compiler, not the Alpha LSP, is the authority.

metadata:
  content_label: sfw
---


# Tiger Style Kotlin

## Purpose

Apply the user's Tiger Style standard to Kotlin code. Priority order, always:
**Safety > Performance > Developer Experience.** The full guide lives in
[references/TIGER_STYLE_KOTLIN.md](references/TIGER_STYLE_KOTLIN.md); this file
is the operational core. When the two disagree, the full guide wins.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-kotlin-tiger-style-apply-tiger-style/SKILL.md (~1635 est. tokens)
