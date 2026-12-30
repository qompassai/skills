---
name: game-video-clip-export
description: >-
  Export a torogao-motion-clip/2 clip with a loss report that reconciles: the
  gated clip-export tool (torogao-format, branch pax/h4-exporters-g8-20261211)
  writes a glTF GLB or Unity Humanoid muscle-curve JSON
  (torogao-unity-humanoid/1), and every channel carries a
  predicted-vs-measured loss ledger — the gate refuses to write an artefact
  whose round-trip does not reconcile. Use when a clip must leave the project
  format for an engine (glTF is the Bevy route), reviewing an export's
  fidelity, or interpreting a loss report. Trigger keywords: clip export,
  clip-export, loss report, H4, glTF export, unity humanoid, muscle curve,
  TG-EXPORT, reconciliation. Also carries video segment-list discipline: an
  edit over a media file is a list of (in, out, label, tags) segments, every
  export a pure function of that list, and stream-copy cuts declare their
  keyframe snap in the export record instead of hiding it. Trigger keywords:
  segment list, stream-copy, lossless cut, EDL, chapters, keyframe snap.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: animation-gap-g8-20261211
  category: animation-motion
  content_label: sfw
---


# Clip Export — the H4 exporter discipline

Built 2026-12-11 (gap G-8 / H4). Record of record:
`~/workspace/animation-gap-g8-20261211/RECORD.md` (sealed
`4ddca9a1…`). Tooling: `crates/torogao-format/src/clip_export.rs` +
the `clip-export` gate bin, on torogao branch
`pax/h4-exporters-g8-20261211` (tip `ecc83b34`, base `ccfdbaa4`;
merge-ready, **not on main** at distillation time — check the
branch state before relying on it).

References index (load on demand, not by default):
- `references/loss-report-contract.md` — per-target channel
  dispositions, probe set, reconciliation tolerances, and the
  worked-export numbers of record.

Plain-English version: nothing leaves the project format silently.
The exporter simulates its own output before writing it, predicts
the worst error per channel, and then an independent reader
measures the actual artefact. If measured loss exceeds the
prediction — or the prediction was understated — the export does
not happen. Dropped channels are named with magnitudes, never
just omitted.

## The two targets

- **glTF (GLB)** — the general engine route. **glTF is also the
  Bevy route**: Bevy imports glTF natively, so there is no separate
  Bevy exporter and none is needed. Skeleton comes from a skeleton
  definition or is read back from an existing GLB
  (`skeleton_from_glb` — the `inject_glb.py` input shape, promoted
  to a gated tool).
- **Unity Humanoid** — emits `torogao-unity-humanoid/1` JSON: a
  muscle-curve document for a Unity Editor importer. **Honest
  limit: no Unity Editor exists in-project**, so this is a contract
  document, not a native `.anim`, and the document itself says so.
  Humanoid muscle table covers the full 55-bone standard set.

Pick glTF unless the consumer is specifically a Unity Humanoid
rig. If the consumer is Bevy, the answer is still glTF.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-video-clip-export/SKILL.md (~2488 est. tokens)
- references/loss-report-contract.md — 3906 bytes
