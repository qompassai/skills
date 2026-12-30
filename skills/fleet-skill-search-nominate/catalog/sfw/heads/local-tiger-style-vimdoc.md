---
name: dev-vimdoc-tiger-style-apply-tiger-style
description: >
  Write or review Vim help files (vimdoc) in the user's Tiger Style: safety-first
  standard for plugin documentation with a verified tag graph, bounded width,
  and deterministic indexes. Use when writing, regenerating, reviewing, or
  debugging doc/*.txt help files, help tags, or plugin documentation for Vim
  or Neovim. Toolchain pairing: vimdoc-language-server for LSP (catalogued in
  Diver; binary not installed on the reference machine at verification time),
  :helptags in Vim/Neovim as the index gate; no formatter is catalogued for
  vimdoc - the 78-column format and the modeline discipline in this guide are
  the format. No DAP - a document format has no debugger. Covers tag grammar
  and namespacing, the link graph as an assertion system, section anatomy,
  code blocks, the tw=78 modeline footer, Neovim's strict vimdoc subset, and
  half-adversarial test splits (duplicate tags, dead links, width violations).
  Trigger keywords: vimdoc, help file, doc/*.txt, helptags, *tag*, |link|,
  ft=help.
license: Apache-2.0
compatibility: >
  Requires Vim 9.2 or Neovim 0.13 for :helptags gates (both verified on the reference machine, 2026-10-17). vimdoc-language-server is catalogued in the user's diver config (lsp/vimdoc_ls.lua, filetype help) but its binary was not installed on the reference machine at verification time, so LSP support is declared, not assumed present. Built for Neovim with the user's diver config; usable by any coding agent that can read the guide and invoke the toolchain.
metadata:
    language: vimdoc
    lsp: vimdoc-language-server
    formatter: not-configured
    dap: not-applicable
    scip_indexer: not-configured
    content_label: sfw
allowed-tools: Read Edit Bash
---


# Tiger Style Vimdoc

## Purpose

Apply the user's Tiger Style standard to Vim/Neovim help files. Priority
order, always: **Safety > Performance > Developer Experience.** The
full guide lives in
[references/TIGER_STYLE_VIMDOC.md](references/TIGER_STYLE_VIMDOC.md);
this file is the operational core. When the two disagree, the full
guide wins. A help file is a contract with a reader who is usually
mid-problem: every tag must resolve, every example must run, and the
index (`doc/tags`) must be regenerable from the text alone.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-vimdoc-tiger-style-apply-tiger-style/SKILL.md (~1755 est. tokens)
- references/TIGER_STYLE_VIMDOC.md — 32767 bytes
- skill.yaml — 1266 bytes
