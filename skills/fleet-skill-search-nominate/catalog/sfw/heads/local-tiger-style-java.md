---
name: dev-java-tiger-style-apply-tiger-style
description: >
  Write or review Java code in the user's Tiger Style: safety-first Java standard with explicit contracts, assertions, bounded work, and disciplined ownership. Use when writing, regenerating, refactoring, reviewing, or debugging Java - especially plain JVM services, CLI tools, and Android-adjacent library code. Toolchain pairing: jdtls (Eclipse JDT LS) for LSP (diagnostics, completions, code actions), google-java-format for formatting, java-debug (the JDT LS debug plugin) for DAP debugging. Covers contract-first design, null discipline with JSpecify annotations, checked/unchecked exception policy, bounded collections and executors, records and sealed types, virtual threads, and half-adversarial test splits. Trigger keywords: virtual threads, Optional, records, sealed classes, NullPointerException, equals/hashCode, Gradle wrapper, checked exceptions, JSpecify. See references/TIGER_STYLE_JAVA.md for the full guide.
license: Apache-2.0
compatibility: >
  Requires a JDK 21+ toolchain (JDK 25 LTS is the primary target) with jdtls (Eclipse JDT LS) for LSP, google-java-format for formatting, and the java-debug plugin for DAP support. Built for Neovim with the user's diver config (lsp/jdt_ls, formatters/google_java_format, lua/dap/java, lua/scip/indexers/java); usable by any coding agent that can read the guide and invoke the toolchain.
metadata:
    evidence:
        strength: reviewer
        supporting-families: 1
        maturity: provisional
    language: java
    lsp: jdtls
    formatter: google-java-format
    dap: java-debug
    scip_indexer: scip-java
    content_label: sfw
allowed-tools: Read Edit Bash
---


# Tiger Style Java

## Purpose

Apply the user's Tiger Style standard to Java code. Priority order, always:
**Safety > Performance > Developer Experience.** The full guide lives in
[references/TIGER_STYLE_JAVA.md](references/TIGER_STYLE_JAVA.md); this
file is the operational core. When the two disagree, the full guide wins.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-java-tiger-style-apply-tiger-style/SKILL.md (~2219 est. tokens)
- references/TIGER_STYLE_JAVA.md — 19284 bytes
- references/bounded-sum-reference.md — 6266 bytes
- references/contracts-data-state.md — 11544 bytes
- references/documentation-rendering.md — 4373 bytes
- references/practice-and-tooling.md — 8439 bytes
- references/runtime-security-concurrency.md — 7405 bytes
- references/sources.md — 3892 bytes
- references/toolchain-and-layout.md — 2634 bytes
- skill.yaml — 1141 bytes
