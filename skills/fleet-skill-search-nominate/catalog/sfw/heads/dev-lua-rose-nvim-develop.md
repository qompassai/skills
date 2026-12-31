---
name: dev-lua-rose-nvim-develop
description: 'Work on the user''s rose.nvim plugin: local in-Neovim AI chat and bounded planner→coder→validation→reviewer workflows, Ollama backend, MCP/flow integration. Use when editing rose.nvim Lua, config, docs, or tests, or when debugging the rose↔flow link.'
compatibility: >
  Requires Neovim 0.13 nightly (rose.nvim's primary target; native mode needs no Plenary, plugin manager, or build step), the rose tree being edited named before editing (in-diver lua/ai/rose/, the Rust serving tree, or the standalone clone), and Flow over MCP stdio for the rose-to-flow link.
metadata:
  content_label: sfw
---


# rose.nvim

## What it is

Local, native Neovim coding workflows. Native mode is the default: no Plenary,
no plugin manager, no build step — `vim.system`-based, `require("rose").setup(opts)`.
Primary target is Neovim 0.13 nightly. Connects to Flow over MCP stdio; Flow
calls back into Rose's native editor tools over a private Neovim socket.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-lua-rose-nvim-develop/SKILL.md (~1736 est. tokens)
