# pixel-sprite-spec/1 — schema and worked examples

## Schema (fields, in canonical order)

- `schema`: the literal string `pixel-sprite-spec/1`.
- `spec_id`: stable id; a changed spec is a new version of the id,
  never a silent edit.
- `consumer`: named surface + org (e.g. "the tool ").
- `artefact_class`: fixture | construction | finished.
- `canvas`: frame_width, frame_height, scale_for_judging.
- `sheet`: columns, rows, width, height, background. Width must
  equal columns x frame_width; height rows x frame_height. Write
  the arithmetic; do not make the reader derive it.
- `reference_bar`: the census numbers this set is calibrated
  against (SoulQuest / Yusha / the reference game rows that apply).
- `palette_policy`: skin_tones, hair_tones, neutral_tones (hex
  lists), max_chromatic_tones_per_hue_family, role ramp tone
  count, role accent tone count.
- `roles[]`: id, station or pass phase, the role's colour ramps,
  its tool/prop signifier.
- `loop`: name, frames (8-12 for primary loops), fps at delivery
  scale, bob_px pattern (one entry per frame), tool_phase_px,
  closure statement.
- `residual`: what the spec does not cover, in prose.

## Worked example A — the tool refinery workers (construction)

Canvas 32x48; sheet 8 columns x 4 rows = 256x192; roles census,
build, gate, records; working loop 8 frames at 8 fps; bob pattern
0,0,-1,-1,0,1,1,0; palette: skin 2, hair 3, dress ramp 3 per role,
accent 1, max 3 chromatic tones per hue family (the reference game ceiling).
Spec : the programme's
`~/app`.

## Worked example B — phlow pass sprites (construction)

Canvas 48x64 (SoulQuest hero geometry); sheet 8x4 = 384x256;
roles planner, coder, reviewer, broker; active loop 8 frames at
8 fps; suit ramp 4 tones per role, accent 1, max 4 chromatic
tones per hue family (SoulQuest discipline 4-6). Spec :
`specs/phlow-pass-sprites.spec.json`.

## Tileset and font blocks

Tileset: cell 32x32, canvas 256x256, grid 8x8 — the SoulQuest
tileset arithmetic. A 64x64-cell variant is 4x4 on the same
canvas; the spec names which.
Pixel font: glyph cell 8x8 (compact) or 8x16 (legible at
terminal scale); charset frozen (ASCII-95 is the default);
baseline row named in px from the cell top; glyphs live on a
sheet assembled under the sheet skill like any other frames.
