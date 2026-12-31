---
name: "ai-mcp-mcp-skill-over-mcp-async-operate-qonfig"
description: "Use qonfig, the project's dotfile manager (Rust port): parse, validate, plan, and apply link/clean/create/shell configs in YAML, JSON, or JSONC via its CLI, MCP server (modern era only), or A2A face; view a config as a 3D scene in its TUI. Use when working with qonfig configs, previewing or applying dotfile changes, or wiring qonfig into fleet tooling."
compatibility: Requires the qonfig Rust port 0.2.0 (CLI, MCP server, or A2A face) and a config in YAML, JSON, or JSONC form.
metadata:
  content_label: sfw
---


# Qonfig — Fleet Skill

Qonfig (qompassai/Qonfig) manages dotfiles: a config file
lists tasks keyed by directive — `defaults`, `clean`,
`create`, `link`, `shell` — and qonfig links sources from
a base directory into their destinations. The Rust port
(0.2.0) carries one core with three faces over a single
dispatch, so CLI, MCP, and A2A calls return identical
results.

## Faces

- **CLI** (hand surface): `qonfig parse|validate|plan|apply
  -c FILE -d DIR`, `qonfig tui -c FILE`, `qonfig selftest`.
  The Python flag shape (`qonfig -d DIR -c FILE`) still
  works and means apply.
- **MCP**: `qonfig serve` on stdio, rmcp, **modern era
  only (2026-07-28)** — sessions open with
  `server/discover`; any `initialize` is refused `-32022`
  by the era guard. Tools: `config_parse`,
  `config_validate`, `config_plan`, `config_apply`,
  `scene3d`, `selftest`. Registry name `ai.qompass/qonfig`;
  `server.json` + `.well-known/` cards in the repo are
  derived from the live surface by `qonfig card` /
  `qonfig server-json` — never hand-edit them.
- **A2A**: `qonfig a2a` on `127.0.0.1:8737` (std::net
  HTTP JSON-RPC). Card at `/.well-known/agent-card.json`;
  `message/send` with a data part `{"tool", "arguments"}`
  runs the MCP tool of that name, synchronously.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-over-mcp-async-operate-qonfig/SKILL.md (~1267 est. tokens)
