---
name: spina-transcoder-drive
description: >-
  Drive spina, the project's Spine-format transcoder (reader/writer
  crate of record, qompassai/spina), from its /opt install at
  0.2.0: one binary, two faces over the same ops core — the
  census/transcode/verify/oracle/selftest CLI and the 7-tool MCP
  face (census, inspect, transcode, verify, oracle, compare,
  selftest) over stdio at protocol era 2026-07-28, with A2A and
  TUI faces beside them. Covers the version-gated reader surface
  (4.2 binary primary; 4.3 binary a narrowed refusal) and the
  corpus census of record. Use when transcoding or verifying
  Spine skeleton artefacts by CLI or MCP, censusing a Spine
  corpus, inspecting one skeleton at reading grain, scoring a
  transcode against oracle exports, or checking what spina will
  and will not read. Trigger keywords: spina, spine-transcode,
  spine skeleton, SPN-READ, selftest, census 249/253, spina mcp,
  tools-list, skeleton-tree.
metadata:
  origin_lane: qompassai
  content_label: sfw
---


# Spina — Spine transcoder (install of record)

## Install of record (/opt) — refreshed 2026-12-20

- Binary: `/opt/spina/bin/spina`, version **0.2.0** (Cargo.toml,
  `server.json`, and the agent card all agree), sha256
  `7827e38d…` (live probe 2026-12-20; the 2026-12-15 build).
  Built from qompassai/spina.
- Correction to the 0.1.0 record: `/opt/spina/bin/spine-transcode`
  is **not** an identical-bytes alias any more — it is a stale
  2026-12-11 build (sha256 `fd5b366f…`) left beside the current
  binary. The install of record is `spina`; do not drive the
  stale name and call it the current surface.
- Home: `/opt/spina/` — migrated 2026-12-08 from
  `/opt/spine-transcode` (which remains as empty directory
  shells; PATH in both shells points at `/opt/spina/bin`).
- Config: none by design. The spec of record is
  `/opt/spina/specs/README.md`; the discovery pair is
  `/opt/spina/specs/server.json` + `agent-card.json` (0.2.0,
  generated from the live tools/list, sourceCommit `c72d39c`).
  `spina card` prints the card; `spina tools-list` prints the
  live tool surface as JSON — both are cheaper ground truth
  than any document, this one included.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/spina-transcoder-drive/SKILL.md (~2668 est. tokens)
