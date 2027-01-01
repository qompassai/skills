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
compatibility: Requires the project install of record on primo — /opt/gguf-radar/bin/gguf-radar v0.1.4 with its specs tree at /opt/gguf-radar/specs/; a host without the /opt install has no scanner of record, and GGUF intake there fails closed.
metadata:
  domain: research-and-evaluation
  content_label: privileged-ops
---

# gguf-radar — GGUF intake scanner (installed)

## Install  (/opt) — 2026-12-08

- Binary: `/opt/gguf-radar/bin/gguf-radar` — since
  2026-12-20 a real-file launcher shim exec'ing the venv
  console script `/opt/gguf-radar/venv/bin/gguf-radar`
  (sha256 `627226d9…`), upstream **v0.1.4**, source commit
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

## Guardrails

- Preconditions: the artefact is a GGUF file (non-GGUF artefacts go to model-gate), the scanner is the /opt install of record at its pinned version, and the artefact has not been loaded, served, or used by any agent before the scan.
- Forbidden: loading, serving, or agent-using a blocked artefact (exit 2, or exit 1 unreadable — also a block); deleting a blocked artefact on scan authority alone — quarantine is by move, and sanitize-then-rescan is the only cure path; scanning without --no-color, whose TTY variance broke a captured report once; citing a verdict from any scanner copy other than the install of record.
- Stop conditions: the scan exits 1 or 2 — the artefact stops at quarantine and nothing downstream proceeds on it; a no-radar environment fails closed — the GGUF stays blocked rather than being waved through by the wrong gate.
- user-escalation: un-quarantining an artefact, or adopting a new scanner version as the install of record, is the user's act — the lane reports the verdict, it does not clear its own blocks.

## Outputs

- Artefacts: the scan verdict per artefact, carried by the exit code (0 pass, 2 block, 1 unreadable-block) with the scanner's findings, and the quarantine move record for any blocked artefact; compare-template and sanitize runs produce their comparison verdict and the sanitized artefact respectively, the latter re-scanned before it counts.
- Homes: the verdict is cited from the intake record that commissioned the scan; quarantined artefacts live in the quarantine home the move names, never deleted on scan authority.
- Formats: the captured scan report from `gguf-radar scan --no-color PATH` (--no-color is part of the invocation of record), cited with the scanner version (v0.1.4) and the install's specs of record.
- Verification: the verdict reproduces by re-running the scan on the same bytes — adjudications are recorded per-sha256 and carry across copies.
- Failure output: the block verdict (exit 1 or 2) with its findings and the quarantine destination — never a load, and never a pass inferred from another gate.