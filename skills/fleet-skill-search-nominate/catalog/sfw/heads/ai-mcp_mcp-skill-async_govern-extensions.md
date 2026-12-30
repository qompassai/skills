---
name: ai-mcp-mcp-skill-async-govern-extensions
description: >-
  The umbrella discipline for the MCP extension domains that do
  not stand alone as skills: Server Cards (SEP-2127,
  experimental), Events in poll mode, the ext-auth shapes
  (Enterprise-Managed Authorization and OAuth Client Credentials
  with JWT-assertion shape, Stable 2026-07-28; experimental DPoP
  and Workload Identity Federation), MCPB packaging (.mcpb zip +
  manifest.json, server.type "binary" for project Rust servers),
  and the experimental vocabulary notes (trust/action annotations
  converging with verification.tool_classes, interceptors
  SEP-2624, variants SEP-2053 track-only). Carries the family
  standing rule (adoption additive; conversion only after a
  recorded trial-and-compare) and the family map across
  ai-mcp-mcp-app-async-author-app-surfaces, ai-mcp-mcp-task-async-author-task-surfaces and ai-mcp-mcp-skill-async-serve-skills. Use when
  a lane meets one of these domains or rules whether a domain
  graduates to its own skill. Trigger keywords: MCP extensions,
  Server Card, SEP-2127, MCPB, ext-auth, tool annotations,
  interceptors, variants, events poll mode.
metadata:
  origin_lane: qompassai
  content_label: sfw
---


# MCP Extensions — the umbrella discipline for the smaller domains

One job: the extension domains whose discipline does not stand
alone get one governed home — named, sourced, and bounded — so
no lane rediscovers them from scratch, mistakes a note for a
spec, or adopts an experimental shape because it was lying
around unlabelled. The domains that DO stand alone have their
own skills (Apps: `ai-mcp-mcp-app-async-author-app-surfaces`; Tasks: `ai-mcp-mcp-task-async-author-task-surfaces`;
Skills over MCP: `ai-mcp-mcp-skill-async-serve-skills`); this skill covers the
rest, each at the weight the evidence gives it.

**Why this shape (the family shape decision, 2026-12-09).** The
primary-source review measured each domain's content volume
firsthand. Tasks (911-line Stable spec, own negotiation,
polymorphic results, five-state lifecycle, dedicated methods
plus notifications, own error code, ten dedicated conformance
scenarios) and Skills (966-line spec plus machine schema plus
dedicated conformance scenarios, and a commissioned consumer —
the registry T2 serving build) each carry a discipline larger
than a reference section can hold, so each stands alone, as
Apps already did. Server Cards are one schema; MCPB is a
~500-line packaging manifest; the auth extensions are a
four-spec reference set whose builds are separate commissioned
lanes; the annotations/interceptors/variants material is
vocabulary- and tracking-size. Those five live here as
per-domain references. **Graduation rule:** a domain leaves
this umbrella for its own skill when a commissioned project
build adopts its discipline (the auth shapes graduate when the
EMA / OAuth CC lanes build, on their records' evidence) — not
when its spec merely grows.

Sources of record: the primary-source review of the twelve
`modelcontextprotocol` repositories in the Apps skill
(`~/workspace/custom-skills/ai-mcp-mcp-app-async-author-app-surfaces/references/primary-sources.md`,
lane B2, 2026-12-09, firsthand per-repo: licence / taken /
not-taken / drift / volume). Licences per domain are recorded
in each reference; this skill's text is re-derived into project
wording, never copied, except for protocol identifiers, method
names, and field names (facts, not expression). Where this
skill and an upstream source ever disagree, the upstream source
governs and the disagreement is named, not silently resolved.

## References index

Load this body first; open references on demand.

- `references/server-cards.md` — Server Cards (SEP-2127,
  experimental): what a card carries, what it deliberately
  omits, why project stdio servers are the case cards do not
  cover, and the note's boundary with the registry family's
  `server.json`.
- `references/events.md` — Events, poll-mode only: the project
  posture that event-shaped information is pulled on the
  client's cadence, never pushed as a second channel, and what
  a future push proposal would have to prove under §4.
- `references/auth-shapes.md` — the ext-auth reference set:
  Enterprise-Managed Authorization and OAuth Client Credentials
  (Stable, 2026-07-28; the JWT-assertion shape), the
  experimental DPoP profile and Workload Identity Federation,
  the framing fact that core authorization lives in the base
  spec, and the disambiguation that `modelcontextprotocol/access`
  is not an auth source.
- `references/mcpb-packaging.md` — MCPB packaging: the `.mcpb`
  zip + `manifest.json` shape, `server.type: "binary"` for
  project Rust servers, `mcpb init` / `mcpb pack`, and the rule
  that runtime-served surfaces are never bundle assets.
- `references/experimental-vocabulary.md` — the tracked
  vocabulary: trust-annotations and action-metadata
  (ex-SEP-1913 / SEP-2061) and their convergence with the
  registry RATINGS ruling's reserved
  `verification.tool_classes`; interceptors (SEP-2624) as
  phlowgard's neighbouring concept; variants (SEP-2053)
  track-only, with the trigger that reopens it.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-async-govern-extensions/SKILL.md (~2804 est. tokens)
- references/auth-shapes.md — 3091 bytes
- references/events.md — 2005 bytes
- references/experimental-vocabulary.md — 3293 bytes
- references/mcpb-packaging.md — 2021 bytes
- references/server-cards.md — 1963 bytes
- skill.yaml — 1191 bytes
