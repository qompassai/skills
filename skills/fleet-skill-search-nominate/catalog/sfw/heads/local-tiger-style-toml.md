---
name: dev-toml-tiger-style-apply-tiger-style
description: >
  Write or review TOML documents and the loaders that consume them in the user's Tiger Style: safety-first standard treating TOML as a contract format (spec v1.0.0 baseline; v1.1.0 syntax only where every consumer is verified) with schema-first discipline, bounded parsing, and deterministic emission. Use when writing, regenerating, reviewing, or debugging TOML configuration files, Cargo and tool configuration, taplo setup, or TOML-generating pipelines. Toolchain pairing: taplo for LSP (diagnostics, schema association), taplo for formatting (taplo fmt) and validation (taplo lint); no DAP - a data format has no debugger. Covers absence-is-omission discipline (TOML has no null), dotted-key and table-definition traps, datetime kind discipline, 64-bit integer and float precision limits, and half-adversarial test splits. Trigger keywords: TOML, taplo, Cargo.toml, dotted keys, inline table, datetime, config file. See references/TIGER_STYLE_TOML.md for the full guide.
license: Apache-2.0
compatibility: >
  Requires taplo 0.10+ for LSP, formatting, and lint gates (verified: taplo 0.10.0 on the reference machine, 2026-10-17). Built for Neovim with the user's diver config (lsp/taplo_ls, formatters/taplo, config/lang/toml module); usable by any coding agent that can read the guide and invoke the toolchain.
metadata:
    language: toml
    lsp: taplo
    formatter: taplo
    dap: not-applicable
    scip_indexer: not-configured
    content_label: sfw
allowed-tools: Read Edit Bash
---


# Tiger Style TOML

## Purpose

Apply the user's Tiger Style standard to TOML documents, their schemas, and
the loaders that consume them. Priority order, always: **Safety >
Performance > Developer Experience.** The full guide lives in
[references/TIGER_STYLE_TOML.md](references/TIGER_STYLE_TOML.md); this
file is the operational core. When the two disagree, the full guide
wins. TOML is a configuration format, so code-oriented rules from the
language templates are adapted to documents, keys, and loaders rather
than copied or invented.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-toml-tiger-style-apply-tiger-style/SKILL.md (~1819 est. tokens)
- references/REFERENCE_AND_LAYOUT.md — 5059 bytes
- references/TIGER_STYLE_TOML.md — 19782 bytes
- references/TOOLCHAIN_AND_TESTING.md — 3315 bytes
- skill.yaml — 1189 bytes
