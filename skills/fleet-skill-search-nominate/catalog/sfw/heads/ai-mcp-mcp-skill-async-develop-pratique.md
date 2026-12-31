---
name: ai-mcp-mcp-skill-async-develop-pratique
description: >-
  Pratique — the project's enforcement gate for rule packs:
  a pure decide() core evaluates text and asset subjects
  against one loaded pack, every decision written to the
  pack's append-only audit log. Installed on primo at
  /opt/pratique, version 0.3.0, registry identity
  ai.qompass/pratique, 3 tools (pratique_check_text,
  pratique_check_asset, pratique_gate_status) plus an MCP
  Apps gate-status surface. Use when pratique is named,
  when a lane needs a pack check, or when its surface,
  packs, or branch state must be established. Trigger
  keywords: pratique, pratique_check_text,
  pratique_check_asset, pratique_gate_status, rule pack,
  decide() gate, ai.qompass/pratique.
metadata:
  origin_lane: qompass
  content_label: sfw
---


# Pratique — enforcement gate for rule packs

## What pratique is (live evidence, 2026-12-19)

- Purpose (primo `/opt/pratique/specs/server.json` and
  `agent-card.json`, read 2026-12-19): "an enforcement gate
  for rule packs. One process loads exactly one rule pack;
  a pure decide() core evaluates text and asset subjects
  against the pack's checks; every decision is written to
  the pack's own append-only audit log."
- Registry identity: **`ai.qompass/pratique`** — re-identified
  from `io.github.qompassai/pratique` by the user ruling of
  2026-12-14, landed on pratique main `0b56255`
  (hatch `~/workspace/pratique-reidentify-20261214/RECORD.md`).
  Publication to the external MCP Registry is user-gated
  and has NOT happened (server.json versionNote).
- Version: **0.3.0** (development register; no 1.0 claim).
  0.3.0 adds the MCP Apps gate-status surface
  (`ui://pratique/gate-status`, SEP-1865), additive only —
  tool text results are byte-identical with/without the
  extension. The installed build's specs pair was generated
  from source commit `3780c33` (gunsmith 0.6.0 card,
  2026-12-11).
- The 2026-10-28 census this skill once carried (landed
  `ffca6c9`, version 0.2.0, purpose/tools "not established",
  "no primo mirror exists") is **superseded in full** — the
  census gap was closed 2026-12-14. Do not quote it as
  current state; it survives only as history in the
  re-identification record.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-async-develop-pratique/SKILL.md (~2279 est. tokens)
