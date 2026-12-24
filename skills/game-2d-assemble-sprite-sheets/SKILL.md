---
name: game-2d-assemble-sprite-sheets
description: >-
  Assemble finished frames into sprite sheets, filmstrips and
  tilesets at the frozen spec's declared geometry — fixed cell,
  row-major role/state/frame order, no resampling ever — and emit
  the assembly manifest (every frame's cell coordinates, role,
  state and index) with a twin-assembly hash proof and a slicing
  round-trip check. Calibrated on the project tileset form
  (256x256) and the Yusha Prototype filmstrip form (second-hand)
  over 32x32 tiles. Use when
  loose frames must become a sheet, when a sheet's layout is
  disputed, or when a consumer (terminal renderer, engine, web
  stage) needs a manifest it can slice against. Trigger keywords:
  sprite sheet assembly, filmstrip, tileset assembly, sheet
  manifest, cell grid, slice round-trip, sheet-forge.
---

# Assemble sprite sheets — geometry is a contract

A sprite sheet is a data structure, not a collage. The consumer —
the terminal render arms behind `diver-terminal-render-sprites`,
an engine importer, a web stage — slices it by arithmetic: cell
size times index. Any frame that is off-grid, resampled, or
silently padded makes every frame after it a lie. This skill is
the assembly contract the project's sheet-forge class of tooling
never had written down: fixed geometry, a manifest, and two
proofs (twin assembly, slice round-trip).

## 1. Geometry (from the frozen spec, never improvised)

- **Cell** — the role canvas from `pixel-sprite-spec/1`
  (48x64 hero, 32x48 chibi worker, 32x32 tile). Every frame in a
  sheet shares the sheet's cell; mixed sizes are separate sheets.
- **Grid** — columns = frames per loop for a filmstrip; rows =
  roles or states, in the spec's declared order. A project
  tileset at 256x256 is 8x8 cells of 32x32. (An earlier draft
  attributed the 256x256 canvas to SoulQuest; the finished
  census found no tileset population at that size in the
  title — the attribution is struck, 2026-12-20.) A refinery
  worker filmstrip set is 8 columns (frames) by 4 rows (roles)
  at 32x48: a 256x192 sheet. A lane-sprite set at 48x64, 8 by 4,
  is 384x256. The arithmetic is written in the manifest, not
  left to the reader.
- **Padding** — zero by default. Gutter or extrude only if the
  spec declares it, with the px count named; consumers that
  bleed at edges are cured by the spec, not by silent margins.
- **Background** — transparent unless the spec names a key
  colour. A key colour is a palette member and counts in the
  palette budget.

## 2. Order

Row-major, always: row = role (or state, for a single-role
sheet), column = frame index. Within a role, states in spec
order; within a state, frames in loop order. The assembler reads
the spec's inventory — never filesystem order, never filename
sorting luck. Two assemblers given the same spec and frames
produce the same sheet or one of them is wrong.

## 3. The manifest

Every assembly emits `manifest.json` beside the sheet:

- spec id + spec SHA-256;
- sheet size, cell size, columns, rows, padding;
- per frame: frame id, role, state, index, cell x/y, pixel
  origin (cell x cell-size), frame SHA-256;
- the sheet's own SHA-256, computed after the write from the
  reloaded file;
- the colour-set digest of the input frames and of the sheet —
  assembly must not mint or lose a single colour.

A consumer that cannot find its frame in the manifest does not
guess coordinates; the manifest is the sheet's interface, in the
same way the project's terminal sprite skill already gates on an
emitted manifest (bbox, opaque count, distinct colours).

## 4. The two proofs

1. **Twin assembly** — assemble twice from the same inputs;
   the two sheets are byte-identical (SHA-256 compared). Any
   nondeterminism (dict order, timestamps in PNG metadata,
   filesystem walk order) is an assembler defect.
2. **Slice round-trip** — slice the sheet by the manifest back
   into frames; every sliced frame's hash equals its source
   frame's hash. This catches off-by-one origins, bleed from a
   neighbouring cell, and resampling, in one pass.

## 5. Scaling law

Nearest-neighbour only, integer factors only, and only at
presentation time (the keeper pack, the terminal arm) — never
inside an assembled sheet. A sheet is stored at 1x. Resampling
filters (LANCZOS, bilinear, bicubic) on pixel art are defects
wherever they appear; one project skill's README pipeline used
LANCZOS on sprite sheets and the result is the standing
counterexample.

## 6. Failure classes

- **SA-1 Resampled frame** — any non-nearest or non-integer
  scaling between the frame file and its cell.
- **SA-2 Midpoint slicing** — cutting a strip by content
  midpoints instead of the grid (the companion-idle lesson:
  grid-exact or it is not sliced, it is guessed).
- **SA-3 Silent pad** — a missing frame replaced by a blank
  cell without a spec line declaring the blank. Missing frames
  refuse the assembly by name.
- **SA-4 Palette drift** — the sheet's colour set differs from
  the frames' colour set (a format conversion crept in).
- **SA-5 Order luck** — layout depends on filename or walk
  order rather than the spec inventory.
- **SA-6 Bleed** — a frame's pixels cross its cell boundary;
  the round-trip hash catches it; the cure is at the frame,
  not the sheet.

## 7. Worked assemblies

- **Project tileset form:** 64 tiles at 32x32 into 256x256,
  8x8, row-major by tile id from the spec; manifest carries all
  64 origins; round-trip returns 64 identical tiles.
- **Yusha-form filmstrip (form second-hand, not re-measured):** one row per character loop, columns
  = the spec's frozen frame count, cell = the character's spec canvas;
  the strip is the unit the terminal arms transmit once and
  animate by placement.
- **Vesper worker set:** 4 roles x 8 frames at 32x48 =
  256x192, transparent background, state rows in spec order.

## 8. Boundary and per-org application

Upstream: frames arrive in-budget
(`game-2d-enforce-palette-budgets`) and on-spec
(`game-2d-specify-sprite-sets`). Downstream: sheets feed
`diver-terminal-render-sprites` (terminal arms),
`game-2d-time-terminal-loops` (timing verification against the
manifest), and `game-2d-prepare-keeper-gates`. Assembly quality
is mechanical and provable; whether the art is keeper quality
remains the user's eye.

- **shameless (NTRanch):** worker filmstrips + station tilesets
  at 32x32.
- **phlow visualizer + lumen (Qompass):** lane-sprite filmstrips
  at 48x64; tilesets 256x256.
Same contract, both orgs; each sheet's manifest names its
consumer and carries that consumer's content label.

## Intake addendum 2026-12-24 — Slice-stack volumes (after §3, The manifest)

Technique adapted clean-room from ply2d (MIT), link intake 2026-12-24. Record: link intake 2026-12-24.

**Slice-stack volumes.** A slice stack presents a voxel volume as horizontal slices drawn back-to-front with a per-slice vertical offset; rotation is faked by re-slicing or by a pre-rendered turntable cache, never by rotating slices in-plane (that shears). (1) Convert once, at a frozen resolution and palette count, into a slice strip plus a manifest naming slice count, pivot, and offset; the strip and manifest are the asset — the source model is provenance. (2) Shade at conversion time (cel bands + outline + projected shadow baked per slice); a stack that needs runtime lighting is a 3D asset wearing a sprite's clothes — send it to the rig route. (3) Cache rotations as discrete steps and name the step size in the manifest; playback picks the nearest cached step, never interpolates between steps. (4) Articulated stack walkers solve limbs with analytic two-bone IK and a gait phase per leg; foot targets come from the gait, not from keyframed slice swaps.
