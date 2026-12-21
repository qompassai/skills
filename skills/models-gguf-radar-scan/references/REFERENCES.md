# Documented basis

The primary sources the procedure in `SKILL.md` rests on, drawn only
from the SKILL.md's own text. The SKILL.md prints no external URL; the
upstream source is named as a repository (Root0ne/gguf-radar) and the
rest of the basis is the project's /opt installed and its
recorded gate trial.

## Upstream source and installed

- Root0ne/gguf-radar — the upstream repository; the installed
  comes from that repo only. Upstream **v0.1.4**, source commit
  `9145f175`.
- Binary : `/opt/gguf-radar/bin/gguf-radar` (sha256
  `627226d9…`).
- `/opt/gguf-radar/specs/VERSION.md` — carries the scanner,
  reference-fixture, and template-store sha256 set; controls live
  beside it (crafted fixtures, template store, `controls_b.py`).
- `/opt/gguf-radar/specs/agent-card.json` — the scanner's card. No
  config artefacts by design; no server.json (CLI binding on the
  card).

## Gate trial 

- T-GATES, 2026-12-08, run from the /opt install: 3/3 GGUF controls
  reproduced. The same gate is folded into fathom as
  `scan_gguf_artifact` (see
  `ai-mcp-mcp-skill-over-mcp-async-drive-fathom`).

## Intake law the verdicts rest on

- Every GGUF is scanned BEFORE first load; FAIL blocks loading,
  serving, and agent use. Invocation :
  `gguf-radar scan --no-color PATH`. Exit codes: 0 = pass, 2 = block,
  1 = unreadable (also a block).
- A blocked artefact is quarantined by MOVE, never deleted on scan
  authority alone; sanitize-then-rescan is the cure path.
  Adjudications are recorded per-sha256 and carry across copies.
- Model artefacts that are not GGUF go to model-gate (see
  `models-gate-run`).
