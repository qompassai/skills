---
name: ai-mcp-mcp-tool-async-profile-annotations
description: >-
  Profile and cure MCP tool annotations on project MCP servers: the four hints
  (readOnlyHint, destructiveHint, idempotentHint, openWorldHint) with spec
  meanings and omitted-defaults (readOnly false, destructive true, idempotent
  false, openWorld true — so an unannotated pure read presents as a
  destructive open-world write), deriving each tool's true profile from its
  handler (filesystem writes and overwrites, network reach, repeat-call
  effects), the fleet failure shapes (blanket write profiles marking deletes
  non-destructive, posture formulas whose idempotent rule degenerates,
  read-only tools that write), and the caveat that annotations are hints,
  never guarantees. Use when annotating MCP tools, auditing or curing a
  server's annotation profile, writing a capability doc's §3 table, or
  reviewing tools/list annotation output. Trigger keywords: annotate MCP
  tools, tool annotations, readOnlyHint, destructiveHint, idempotentHint,
  openWorldHint, ToolAnnotations, annotation profile, spec defaults.
license: Apache-2.0
compatibility: Requires an project MCP server under audit or authoring, with each tool's handler source available — a profile is derived from the handler, never from the tool's name or description alone.
metadata:
  content_label: sfw
---


# MCP Tool Annotations — the profiling method

One job: every tool on an project server carries all four annotation
hints, set explicitly, and each hint's value is **derived from what
the handler actually does** — never inherited from a blanket
profile, a naming guess, or a posture formula nobody checked
against the code.

## References index

Load this body first; open references on demand.

- `references/fleet-failure-shapes.md` — the failure catalogue from
  the 2026-12-11 fleet capability-doc rollout (~40 servers probed
  live): each failure shape with its named instances (bloch,
  slipway, torogao-session, fathom, blender-gate, duenna, pratique,
  tackle, spina, meister, and the no-annotation cohort). Read it
  when auditing a server — match the server against the catalogue
  before profiling tool by tool.

Sources of record: the capability-doc format spec §3
(`~/workspace/user/files/format-bulleted.md` — the four hints' spec
wording, defaults-when-omitted, and the hints-are-not-guarantees
caveat, each with its MCP schema citation) and the rollout record
(`~/workspace/mcp-capability-docs-rollout-20261211/RECORD.md`).
Spec citations: [MCP schema —
`ToolAnnotations`](https://modelcontextprotocol.io/specification/2026-07-28/schema)
and [MCP —
Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).
Companion skills: `ai-mcp-mcp-skill-async-apply-tiger-style` Rule 5 states the
project's annotate-from-birth mandate and the declared-vs-detected
gate; this skill owns the per-tool profiling method that produces
values satisfying it.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-tool-async-profile-annotations/SKILL.md (~3695 est. tokens)
