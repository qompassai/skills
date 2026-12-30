# Touch map — where the curation stage sits

- **Upstream (captures):** video ingest / rendered passes. The
  sibling route for a capture that should become rig data rather
  than frames is `game-authoring-turn-video-to-rig-animation`.
- **This stage:** `game-2d-curate-captured-sequences` — thin,
  tiles-as-frames, LOOP-CLOSURE gate, curation manifest.
- **Downstream:** `game-2d-specify-sprite-sets` (the curated
  selection becomes a loop-inventory entry in the frozen set
  spec), then `game-2d-assemble-sprite-sheets` (assembly + its
  twin/slice proofs), `game-2d-enforce-palette-budgets` (palette),
  `game-2d-time-terminal-loops` (timing), and
  `game-2d-prepare-keeper-gates` (the user's eye).
- **Programme:** cross-medium animation pipeline
  (goal `solve-the-cross-medium-animation-pipeline`), sprites /
  pixel-art strand. Design + account: hatch
  `~/workspace/spriteship-candidates-20261227/` (C1-DESIGN.md,
  ACCOUNT.md). Origin census: hatch
  `~/workspace/spriteship-census-20261227/CENSUS.md` candidate C1.
