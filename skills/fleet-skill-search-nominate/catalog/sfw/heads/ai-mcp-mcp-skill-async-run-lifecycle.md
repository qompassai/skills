---
name: ai-mcp-mcp-skill-async-run-lifecycle
description: >-
  Take an project MCP server from intake to a landed, probed, card-agreeing,
  registry-published release: enrolment and repo standard; project-shape build;
  install; live probe and contract diff; Agent Card agreement; registry,
  catalogue, and client-config publication; landing verification. Trigger when
  building, landing, releasing, probing, enrolling, or bringing a new or changed
  MCP server into the fleet; when a server's tools, card, server.json, registry
  entry, or client configs disagree; or when the request is vague — "the new
  server needs checking", "get this MCP ready", "make the fleet see it".
allowed-tools: Read Grep Glob Bash Write Edit
compatibility: Requires the server's primo mirror (or a fresh clone) and the Rust toolchain; install and publication surfaces live on primo (/opt/<server>, the MCP Registry route).
metadata:
  content_label: sfw
  category: fleet-ops
---


# MCP Server Lifecycle

## 1. Plain-English version

An MCP server is not landed because its code compiles or because one client
can call it. It is landed when the same release is present and in agreement
on every surface that describes or consumes it: the repository, the installed
binary, the live `tools/list`, `server.json`, the Agent Card, the MCP
Registry or catalogue entry where one applies, and the client configurations
that are supposed to load it. This skill owns that whole journey. It routes
each stage to the skill that owns the stage's craft, states the gates in
order, and refuses to call a release landed while any named surface still
describes a different server.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-async-run-lifecycle/SKILL.md (~3941 est. tokens)
