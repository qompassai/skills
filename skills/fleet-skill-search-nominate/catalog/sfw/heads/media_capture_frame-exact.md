---
name: media-capture-frame-exact
description: "Use when capturing a web surface — a page, web view, or browser-rendered scene — as an exact frame sequence: frame-exact capture at a fixed rate (60 fps recording by construction, not by wall clock), driven by a virtual clock injected before page scripts run. Applies to verdict pack frames, clip export from web-adjacent surfaces, parity checks of browser-rendered material, and any capture whose frames must be gated against a frozen spec. Replaces wall-clock screen recording, which drops and duplicates frames silently."
license: MIT
metadata:
  content_label: sfw
---


# Frame-Exact Capture (virtual clock)

## References index

- `references/virtual-clock-frame-capture.md` — the project spec of
  record for the technique: clock replacement before page scripts,
  exact 1/60 s stepping, ready-flag gating, the Range-capable server
  requirement, the page-side ready-flag contract and client snippet,
  and the labelled comparison builder. Read it before changing the
  tool or writing a page meant to be captured.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/media-capture-frame-exact/SKILL.md (~2182 est. tokens)
- fixtures/virtual-clock-fixture.html — 2473 bytes
- references/virtual-clock-frame-capture.md — 8081 bytes
- scripts/compare_sheet.py — 3129 bytes
- scripts/frame_capture.mjs — 18937 bytes
