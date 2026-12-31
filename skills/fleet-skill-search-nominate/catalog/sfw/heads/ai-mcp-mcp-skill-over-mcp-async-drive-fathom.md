---
name: ai-mcp-mcp-skill-over-mcp-async-drive-fathom
description: >-
  Drive fathom, the project's reverse-engineering MCP server, from
  its /opt install: profile-based tool surfaces (core 17 tools by
  default; apple/art/games/ghidra/js/managed/media/observe/web
  packs; full = 352 tools), the folded-in model-intake gates
  (scan_gguf_artifact, scan_model_artifact), and the handshake
  discipline for its modern-era-only rmcp face. Use when a lane
  needs fathom's census, extraction, disassembly, or intake-scan
  tools, or needs to know which profile a surface lives in.
  Trigger keywords: fathom, fathom serve, --profile,
  scan_gguf_artifact, scan_model_artifact, tools/list census.
compatibility: Requires the fathom MCP server (live seat session or installed build) serving the tools this skill covers.
metadata:
  origin_lane: qompassai
  content_label: sfw
---


# Fathom — the RE MCP server (install of record)

## Install of record (/opt) — 2026-12-10

- Binary: `/opt/fathom/bin/fathom` (sha256 `e7a398a0…`),
  version 0.2.0 (server.json pair: Fathom /
  [fold-back note 2026-12-19: this is the 2026-12-10 install
  record, NOT the current pin — the live binary is fathom
  0.9.10, sha256 `71b80772…`, 322 tools full profile, per the
  2026-12-19 FR-01 + FR-05 deployment refresh section below;
  verified firsthand against /opt at that deployment. The
  0.9.9 pin (`cf42b1cb…`) it supersedes is kept as
  `/opt/fathom/bin/fathom.bak-20261219-pre-fr01-fr05-0.9.9`.
  Pin cure 2026-12-25: superseded again — the live binary
  is fathom 0.13.0, sha256 `d0034580…`, 352 tools full
  profile, per the 2026-12-25 pin-cure section at the end
  of this file; re-probed firsthand against /opt for that
  cure.]
  ai.qompass/fathom), built from main `4d03fbaa`
  (the serve-verdict composition landing, refreshed
  2026-12-10; prior install was main `fe3712b`,
  sha `9207c953…`, the corpus-screen intake fold
  landing of the same day). The MANIFEST §7.2 install
  record (main `d2205af`, 8 core tools, sha `5aa9918a…`)
  is superseded by these landings — do not cite it.
- Companion: `/opt/fathom/tools/fathom-tui` (sha256 `f5c1c2fc…`).
- Config: none shipped. The server reads an operator-local
  fathom.toml; `/opt/fathom/config/` stands empty by design.
- Card: `/opt/fathom/specs/agent-card.json` (sha256
  `c6180e3a…`; regenerated from the installed binary,
  2026-12-10: 272 total tools full profile / 15 default;
  joins the server.json pair; carries the per-profile
  skill census).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-over-mcp-async-drive-fathom/SKILL.md (~5909 est. tokens)
