---
name: ai-mcp-mcp-app-async-author-app-surfaces
description: >-
  Author MCP Apps surfaces (the io.modelcontextprotocol/ui
  extension, SEP-1865) on project MCP servers, following the
  gunsmith pilot pattern of record: advertise the extension with
  mimeTypes ["text/html;profile=mcp-app"], enable resources,
  serve ONE ui:// surface per server rendered at read time from
  live data, link it from the backing tool's _meta.ui.resourceUri,
  keep the tool's text result byte-identical with or without the
  extension (structural degradation), CSP with no external
  origins and no host permissions, the modern-era guard fix for
  resources methods, and the two-session protocol proof as the
  acceptance gate. Reconciled 2026-12-09 against the primary
  sources (ext-apps Stable specification 2026-01-26 and the
  eleven sibling MCP repositories); see
  references/primary-sources.md. Use when adding, reviewing, or ruling fit for
  an Apps surface on any fleet MCP server, or when running a
  Phase-2 rollout lane. Trigger keywords: MCP Apps, SEP-1865,
  io.modelcontextprotocol/ui, ui://, mcp-app, census dashboard.
metadata:
  origin_lane: qompassai
  content_label: sfw
---


# MCP Apps — the project authoring discipline (SEP-1865)

One job: every MCP Apps surface in this project is built the same
way the gunsmith pilot was built — one read-only `ui://` surface
per server, rendered at read time from live data, linked from a
tool that keeps answering in plain text exactly as before — and
proven by the same two-session protocol test before it is called
done.

**Stated plainly: no project client renders Apps yet.** Diver and
the agent runtimes display nothing from this extension today.
This is build-ahead conformance work (user ruling 2026-12-09
20:37 PT, overruling the audit's DEFER recommendation): the
surfaces are built now and proven by scripted protocol tests, so
the fleet is conformant and evidenced the day an project client —
or a third-party host — can render them. Never present an Apps
surface as usable UI for the user; its value until a renderer
exists is the conformance evidence. An Apps surface is an
addition to a server's existing surfaces (Slint apps, files,
plain tool text), never a replacement for any of them.

Sources of record: the extensions audit's Apps section
(`~/workspace/mcp-extensions-audit-20261209/AUDIT.md` §3 and its
§10 addendum for item 5) and the pilot implementation itself —
branch `pax/gunsmith-apps-pilot-20261209` (gunsmith 0.4.0,
commit `250f4a0`) in the primo mirror `~/.GH/Qompass/gunsmith`,
chiefly `src/app.rs` (the surface), `src/server.rs` (the
wiring), `src/guard.rs` (the era-guard fix), and `tests/apps.rs`
(the protocol proof). The fleet rollout record is
`~/workspace/mcp-apps-rollout-20261209/RECORD.md`. Where this
skill and the pilot code ever disagree, the pilot code plus its
passing proof govern, and the disagreement is named, not
silently resolved.

## References index

Load this body first; open references on demand.

- `references/pilot-pattern.md` — the pilot's implementation in
  depth: the exact capability construction, resource and tool
  `_meta` shapes, the render-at-read-time handler, the payload
  embedding escape, the bridge script's behaviour, and the
  era-guard code, each traced to its file in the gunsmith tree.
- `references/protocol-proof.md` — the acceptance proof in
  depth: how `tests/apps.rs` builds its fixture fleet and
  scripted stdio client, what each of the five tests asserts,
  the guard's own unit cases, and the battery numbers the pilot
  banked (53/53, clippy/fmt clean).
- `references/primary-sources.md` — the 2026-12-09
  reconciliation against the twelve primary-source MCP
  repositories: per-repo licence, what was taken into this
  skill, what was deliberately not taken and why, the drift
  found (including one correction to this skill's own text),
  and each domain's content volume for the extensions-skill
  family. Read it before citing any sibling extension
  (Tasks, Skills-over-MCP, tool annotations, MCPB, Server
  Cards, auth, interceptors, variants) from this skill.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-app-async-author-app-surfaces/SKILL.md (~5944 est. tokens)
- references/pilot-pattern.md — 7412 bytes
- references/primary-sources.md — 17165 bytes
- references/protocol-proof.md — 4659 bytes
- skill.yaml — 852 bytes
