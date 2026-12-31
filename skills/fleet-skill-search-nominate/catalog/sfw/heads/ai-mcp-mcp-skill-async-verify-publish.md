---
name: ai-mcp-mcp-skill-async-verify-publish
description: >-
  Verify that every published surface of an project MCP agrees on name and
  version before a release is called landed, covering crates, the MCP
  Registry, agent cards, server.json and the installed binary.
allowed-tools: Read Grep Glob Bash Write Edit
compatibility: Requires primo — the DNS-auth key of record and registry credentials live in primo's shell / pass store only, and publishing surfaces are reached from primo.
metadata:
  content_label: sfw
---

# MCP Publish Surface Verification

## Reconcile the names before publishing

- List every surface the release will touch before publishing anything, naming the crate, the GitHub repo, the Registry record, the agent card, the server.json copies and the installed binary.

- Resolve the exact published name for each surface from that surface itself, and never assume a bare short name is the published name, because bare names have resolved to packages owned by strangers while the project package carried a longer suffixed name.

- Read the rendered README the Registry will parse rather than the local file alone, because the Registry takes its mcp name from the rendered README and a helper that sent the README text as a filename produced a 17 byte rendered result.

- Freeze one version string for the release and write it into the crate, the agent card, the server.json copies and the Registry record in the same pass, after checking which server.json copies are live and which are mirrors or archival copies.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-async-verify-publish/SKILL.md (~3253 est. tokens)
