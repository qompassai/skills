---
name: models-gguf-radar-scan
description: >-
  Run gguf-radar, the project's GGUF intake scanner, from its /opt
  install: scan/compare-template/sanitize, the exit-code contract
  (0 pass, 2 block, 1 unreadable-block), and the intake law (every
  GGUF is scanned BEFORE first load; FAIL blocks loading, serving,
  and agent use; quarantine by MOVE, never delete on scan
  authority). Use when a GGUF artefact enters the project, when a
  scan verdict needs citing, or when checking the scanner's own
  version and control hashes. Trigger keywords: gguf-radar, GGUF
  scan, intake gate, quarantine, sanitize, scan --no-color.
---

# gguf-radar — GGUF intake scanner (installed)

## Install  (/opt) — 2026-12-08

- Binary: `/opt/gguf-radar/bin/gguf-radar` (sha256
  `627226d9…`), upstream **v0.1.4**, source commit
  `9145f175` (Root0ne/gguf-radar — the installed
  comes from that repo only).
- Specs : `/opt/gguf-radar/specs/VERSION.md`
  carries the scanner, reference-fixture, and
  template-store sha256 set; controls live beside it
  (crafted fixtures, template store, `controls_b.py`).
  Card: `/opt/gguf-radar/specs/agent-card.json`. No
  config artefacts by design; no server.json (CLI
  binding on the card).

## Surface and verdict law

Subcommands: `scan`, `compare-template`, `sanitize`.
Invocation : `gguf-radar scan --no-color PATH`
(colour/TTY variance broke a captured report once; the
flag is part of the contract). Exit codes: **0 = pass,
2 = block, 1 = unreadable (also a block)**. A blocked
artefact is quarantined by MOVE, never deleted on scan
authority alone; sanitize-then-rescan is the cure path.

Gate trial  (T-GATES, 2026-12-08, from the /opt
install): 3/3 GGUF controls reproduced. The same gate is
folded into fathom as `scan_gguf_artifact` (see
ai-mcp-mcp-skill-over-mcp-async-drive-fathom); model artefacts that are not GGUF go to
model-gate (see models-gate-run). Adjudications are
recorded per-sha256 and carry across copies.
