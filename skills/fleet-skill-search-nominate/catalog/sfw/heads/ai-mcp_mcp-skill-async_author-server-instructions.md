---
name: ai-mcp-mcp-skill-async-author-server-instructions
description: >-
  Author and wire the MCP server `instructions` string on project MCP
  servers: front-load the single most important rule into a
  self-sufficient first line of at most 250 chars, keep the whole
  string at or under the 2,048-char client truncation ceiling, plain
  prose for purpose and short imperative lines for rules, call rules
  paired with skip rules, embed the text with include_str! from
  src/instructions.md and set it in get_info, and ship the limits
  test (non-empty / total ≤2,048 / first line ≤250 / no nonexistent
  tool names). Use when wiring MCP instructions, drafting or redrafting
  a server's instructions string, fixing an over-limit or single-line
  instructions string, or reviewing a capability doc's §1 draft.
  Trigger keywords: MCP instructions, server instructions, get_info
  instructions, wire MCP instructions, instructions.md, include_str!,
  2048 chars, first line 250, Context7, deferred server.
license: Apache-2.0
metadata:
  evidence:
    strength: independent
    supporting-families: 3
    maturity: corroborated
  content_label: sfw
---


# MCP Server Instructions — the authoring pattern

One job: every project MCP server carries an `instructions` string
that still steers the model correctly **after the worst client
truncation the fleet knows about** — because the string is written
for that truncation, embedded as a file, set in `get_info`, and held
inside its limits by a shipped test, not by care.

## References index

Load this body first; open references on demand.

- `references/survey-evidence.md` — the 2026-12-11 fleet survey of
  `instructions` in the wild (GitHub, Context7, Everything, Tavily,
  Cloudflare Radar/Container, Firecrawl, and the absence evidence):
  the client-truncation facts, the Context7 A/B finding, and what
  the good examples share. Read it before citing survey numbers or
  re-deriving the limits.
- `references/shipped-limits-test.md` — the template's shipped test
  verbatim in substance (the three Convention 1 tests from
  `src/server.rs` on branch `pax/wannier-mcp-capdoc-20261211`) plus
  the template's skeleton string. Read it when implementing the
  test in a server that does not inherit the template.

Sources of record: the survey
(`~/workspace/mcp-instructions-survey-20261211/SURVEY.md`), the
template's authoring guidance
(`template/docs/INSTRUCTIONS-AUTHORING.md` on primo branch
`pax/wannier-mcp-capdoc-20261211` @ 6d7e07e, wannier
rmcp/mcp-app-repo template), and the capability-doc format spec §1
(`~/workspace/user/files/format-bulleted.md`). Companion skills:
`ai-mcp-mcp-skill-async-apply-tiger-style` states the general build rules for project
MCPs; this skill owns only the `instructions` field.
`a2a-agent-cards-author` is about A2A agent cards, not this wire feature.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-async-author-server-instructions/SKILL.md (~2553 est. tokens)
- references/shipped-limits-test.md — 4450 bytes
- references/survey-evidence.md — 3513 bytes
- skill.yaml — 874 bytes
