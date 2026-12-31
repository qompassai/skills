---
name: ai-mcp-mcp-client-async-maintain-sf-client
description: 'Work on sf-mcp, the Neovim client module for Salesforce''s Hosted MCP servers: Lua client over Streamable HTTP, OAuth 2.0 + PKCE via an External Client App, pass-held credentials, and the :SfMcp* commands. Use when editing sf-mcp''s lua/salesforce/mcp.lua, wiring it into an editor, or walking its one-time org-side setup. Not the sf CLI, not Code Analyzer, not AgentScript.'
allowed-tools: Read Grep Glob Bash Write Edit
compatibility: Requires Neovim with the sf-mcp module installed and a Salesforce org with the External Client App setup done; credentials come from `pass`, never from files in the repo.
metadata:
  content_label: sfw
---


# sf-mcp — Salesforce Hosted MCP client for Neovim

## What it is (and is not)

`qompassai/sf-mcp` is a **client**, not a server. Salesforce hosts the
MCP servers; this single Lua module (`lua/salesforce/mcp.lua`, 549
lines at the pin) speaks JSON-RPC over HTTPS (Streamable HTTP, MCP
protocol `2025-06-18`) directly — a remote hosted server cannot be
spawned locally, so there is no stdio transport and nothing to launch.
Every tool call runs as the signed-in Salesforce user, under that
user's field-level security and sharing rules.

Companions, not substitutes: `salesforce-org-run-workflows` (sf CLI org
work), `salesforce-code-analyzer-scan` (scans), `dev-agentscript-agentforce-author-agents`
(Agentforce authoring). sf-mcp is the in-editor hosted-MCP route.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-client-async-maintain-sf-client/SKILL.md (~1424 est. tokens)
