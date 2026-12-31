---
name: ai-mcp-mcp-skill-over-mcp-async-operate-seahawk
description: >-
  Operate seahawk, the project's authenticated MCP broker:
  Unreal Engine's built-in MCP behind token auth and
  class curation (read/write/execute, execute default-deny),
  the S4 computer-use provider, the Blender provider packs, and
  the TargetAdapter packs (Unity, Godot, generic-GUI floor) —
  all under an append-only op log. The deployed primo config
  serves the full 42-tool profile by default; the core profile
  is 4 tools. Use when brokering editor or GUI actions through
  seahawk, enabling an execute-class tool, or auditing what was
  applied. Trigger keywords: seahawk, broker, agent_token,
  operator_token, execute default-deny, op log, tool_profile,
  code.feedback, target.list, seahawk_fetch.
compatibility: Requires seahawk on primo (install of record /opt/seahawk/bin/seahawk) with its deployed token-auth config and the target provider pack the task names.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: qompass
  content_label: sfw
---


# Seahawk — authenticated broker (UE MCP + computer use)

Sources of record: primo `~/.GH/Qompass/seahawk`; install of
record primo `/opt/seahawk/bin/seahawk` (live stdio probes
2026-12-19: `server/discover` era 2026-07-28, tools/list at
both profiles). Census SERVERS.md §seahawk (longest entry in
the manifest — read it before acting). Full census:
`references/live-census-20261219.md`.

**Version care — there is no single version of record, and
the surfaces must be named, not averaged.** The primo
checkout sits on branch `pax/crates-mcp-names-20261117` @
`6e05a09` (2026-12-10; `server.json` and the agent card dirty
in the working tree) — not main. On that checkout:
`server.json` top-level reads **0.3.1** (the same register
origin/main now carries in both its `server.json` and its
`Cargo.toml`), `server.json`'s package entry reads **1.2.0**
(the legacy release line; git tags run to v1.3.1 on other
commits), and the checkout `Cargo.toml` reads **1.0.2**. The
/opt specs (gunsmith 0.7.0, 2026-12-15, from `6e05a09`)
repeat the same split. The modern-era `server/discover`
response carries no `serverInfo` version, so no probe can
settle the stamp: quote a version only with its surface
named, and treat a one-act restamp of the tree's surfaces as
owed work, not as a fact to paper over.

## Why it exists

Epic's editor MCP server is powerful and completely
unauthenticated — any local process reaching its loopback
port gets the full surface including in-editor Python.
Agents never touch that raw server; seahawk is the only route.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-over-mcp-async-operate-seahawk/SKILL.md (~2550 est. tokens)
