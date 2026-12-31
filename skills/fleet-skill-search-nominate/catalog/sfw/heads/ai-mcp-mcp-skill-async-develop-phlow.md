---
name: ai-mcp-mcp-skill-async-develop-phlow
description: 'Work on phlow, the user''s agent runtime (Rust workspace only; the legacy Python tree was removed 2026-12-19): bounded planner→coder→reviewer workflows with a shared safe runtime for CLI, TUI, MCP, and the A2A face, plus operator-approved checks. Use when editing phlow crates or its MCP surface (the eight phlow_* tools), or when debugging the phlow↔rose MCP/editor link.'
allowed-tools: Read Grep Glob Bash Write Edit
compatibility: Requires the primo mirror of qompassai/phlow and the Rust toolchain; the legacy Python tree is gone and is not a reference.
metadata:
  content_label: sfw
---


# flow (phlow)

## What it is

Local, bounded planner → coder → reviewer agent workflows with real file tools
and a host-enforced verification gate. CLI, terminal UI, and MCP server share
one safe runtime. Ollama is the default backend. POSIX file I/O with
containment; read-only defaults; explicit operator-reviewed TOML config with
fixed approved check argv.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-async-develop-phlow/SKILL.md (~4318 est. tokens)
