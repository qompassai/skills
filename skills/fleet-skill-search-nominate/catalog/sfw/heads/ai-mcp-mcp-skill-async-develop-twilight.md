---
name: ai-mcp-mcp-skill-async-develop-twilight
description: >-
  Twilight — the Qompass fleet's local-engines front desk: a Rust
  MCP server that detects and drives local model engines, and
  aligns fine-tuning and abliteration tracks for the
  lumen-side pipelines under intake, provenance, and
  measurement gates. Installed on primo at /opt/twilight,
  version 0.3.0, registry identity ai.qompass/twilight, 12
  tools (twilight_info, engine_detect, engine_health,
  model_census, track_plan, dataset_manifest_create,
  finetune_run, abliteration_run, job_status, job_list,
  artefact_list, artefact_verify) plus an MCP Apps census
  board. Use when editing twilight, planning its next stage
  gate, or establishing its installed surface. Trigger
  keywords: twilight, local engines, engine_detect,
  model_census, finetune_run, abliteration_run, Slice C,
  stage gate, CHECKLIST.md, ai.qompass/twilight.
allowed-tools: Read Grep Glob Bash Write Edit
compatibility: Requires twilight installed on primo at /opt/twilight (project MCP server, ai.qompass/twilight) and the Rust toolchain for source work.
metadata:
  origin_lane: qompassai
  content_label: sfw
---


# Twilight — local-engines front desk

## What twilight is (live evidence, 2026-12-19)

- Purpose (primo `/opt/twilight/specs/server.json` and
  `agent-card.json`, read 2026-12-19): "A local-engines
  front desk for the SFW fleet: detects and drives local
  model engines, and aligns fine-tuning and abliteration
  tracks for the lumen-side pipelines under intake,
  provenance, and measurement gates."
- One Rust binary, three faces (repo `src/lib.rs` on
  main): an rmcp MCP server (modern era only), a terminal
  UI over the same state, and a detached job runner.
  Rose is the default engine.
- Registry identity: **`ai.qompass/twilight`**.
- Version: **0.3.0** — the installed binary
  (`/opt/twilight/bin/twilight --version`), the /opt specs
  pair, `Cargo.toml` on main, and `CITATION.cff` on main
  all agree. Development register; no 1.0 claim.
- The pre-refresh skill contradicted itself: its top half
  described a public repo with **no source and no
  `server.json`**, a version surface capped at the
  CITATION.cff 0.1.0 stamp, and a read-only A1 posture,
  while its own install section described the 0.2.0 tracks
  build at /opt. **The install half was the true half in
  direction, and both halves are now superseded**: the
  source is on GitHub main (see Repo), the installed build
  is 0.3.0, and the run tools execute as gated jobs. The
  old text survives only as history in the landing records
  — do not quote it as current state.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-async-develop-twilight/SKILL.md (~3672 est. tokens)
