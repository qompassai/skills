---
name: game-2d-assemble-sprite-sheets
description: >-
  Assemble frames into sprite sheets, filmstrips and tilesets at the frozen
  spec's geometry — fixed cell by default (optional trim-strip form: each
  frame trimmed to its bounding rect, offset in manifest), row-major
  role/state/frame order, no resampling ever — and emit the assembly manifest
  (frame cell or trim/sheet rects, role, state, index, mount points, collision
  footprints) with twin-assembly hash proof and slicing round-trip check. Pick
  a route by the control it needs (route table); measure body-box alignment
  with measure_alignment.py — per-frame baseline offset vs row and sheet
  reference, reported, never assumed. Calibrated on estate tileset (256x256)
  and Yusha filmstrip forms (32x32 tiles). Use when loose frames must become a
  sheet, a layout is disputed, or a consumer needs a sliceable manifest.
  Trigger keywords: sprite sheet assembly, filmstrip, tileset assembly, sheet
  manifest, cell grid, slice round-trip, sheet-forge, trim-strip, mount
  points, collision footprint.
compatibility: >
  Requires python3 to run the bundled scripts/measure_alignment.py against a sheet and its manifest; assembly geometry comes from the frozen spec named by the job, never from the frames' own bounds.
metadata:
  category: game-2d
  content_label: sfw
  phi_handling: none
  origin_lane: shameless-pixel-skills-20261220
---

# Assemble sprite sheets — geometry is a contract

A sprite sheet is a data structure, not a collage. The consumer —
the terminal render arms behind `diver-terminal-render-sprites`,
an engine importer, a web stage — slices it by arithmetic: cell
size times index. Any frame that is off-grid, resampled, or
silently padded makes every frame after it a lie. This skill is
the assembly contract the estate's sheet-forge class of tooling
never had written down: fixed geometry, a manifest, and two
proofs (twin assembly, slice round-trip).

## 1. Geometry (from the frozen spec, never improvised)

- **Cell** — the role canvas from `pixel-sprite-spec/1`
  (48x64 hero, 32x48 chibi worker, 32x32 tile). Every frame in a
  sheet shares the sheet's cell; mixed sizes are separate sheets.
- **Grid** — columns = frames per loop for a filmstrip; rows =
  roles or states, in the spec's declared order. An estate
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
- **Form** — fixed-cell unless the spec declares the trim-strip
  form (§3A). Fixed-cell is the default and the historical form:
  a manifest with no `form` field is a fixed-cell manifest. The
  trim-strip form changes where a frame's pixels sit in the
  sheet, never what they are — no pixel is resampled in either
  form (§5).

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
- `form` — present only when the assembly is not fixed-cell
  (`"form": "trim-strip"`); absence means fixed-cell, so every
  manifest emitted before the trim-strip form existed — and
  every fixed-cell manifest since — reads unchanged;
- per frame: frame id, role, state, index, cell x/y, pixel
  origin (cell x cell-size), frame SHA-256; in the trim-strip
  form, `trim_rect` and `sheet_rect` in place of the cell
  coordinates (§3A);
- per frame, when the spec declares them: `mount_points` and
  `collision_footprint`, copied verbatim from the spec's attach
  block (§3B) — absent on frames that declare neither;
- the sheet's own SHA-256, computed after the write from the
  reloaded file;
- the colour-set digest of the input frames and of the sheet —
  assembly must not mint or lose a single colour.

A consumer that cannot find its frame in the manifest does not
guess coordinates; the manifest is the sheet's interface, in the
same way the estate's terminal sprite skill already gates on an
emitted manifest (bbox, opaque count, distinct colours).

## 3A. The trim-strip form (optional)

Adopted 2026-12-27 from the spriteship census (hatch
`~/workspace/spriteship-census-20261227/CENSUS.md` §6 C2; Owner
commission the same day). The vendor's trim-strip atlas — each
frame trimmed to its bounding rect, offset preserved in
metadata — rebuilt as an estate form. Fixed-cell (§1–§3) stays
the default; this form is taken only when the spec declares it.

- **Trim** — each frame is cropped to the bounding rect of its
  non-background pixels (background: transparent, or the spec's
  key colour where one is declared). The crop is measured, not
  chosen: the rect is the smallest axis-aligned rect holding
  every non-background pixel.
- **Packing** — the same row-major role/state/frame order as
  fixed-cell: one row per role/state row, frames left-to-right
  in loop order at their trimmed widths, rows stacked at the
  row's greatest trimmed height. Padding zero by default; a
  spec-declared gutter is honoured exactly as in fixed-cell.
  Layout derives from the spec inventory and the measured
  rects — never from filenames or walk order (SA-5 stands).
- **Manifest** — `"form": "trim-strip"` at the top level; per
  frame, `trim_rect` [x, y, w, h] (the bounding rect inside the
  source frame) and `sheet_rect` [x, y, w, h] (where those
  pixels sit in the sheet) replace cell x/y and pixel origin.
  `cell` still names the source frame size — it is the canvas
  reconstruction works on. There is no `grid`: rows share no
  column width, and the per-frame rects are the arithmetic.
- **Reconstruction (the consumer contract)** — an empty
  cell-sized canvas with the frame's sheet_rect pixels pasted
  at (trim_rect.x, trim_rect.y) reproduces the source frame
  exactly. The offset is the whole mechanism; a consumer that
  pastes at the sheet_rect origin and calls it the frame has
  misread the form.
- **Fully-background frames** have no bounding rect. An
  undeclared one refuses the assembly by name (SA-3's rule —
  it is a missing frame wearing a file). A frame the spec
  declares blank records `trim_rect` [0, 0, 0, 0] and a
  zero-size `sheet_rect` at its row position, and reconstructs
  to the transparent frame.
- **The honest trade** — trim-strip buys texture economy with
  the fixed-cell form's arithmetic simplicity. A consumer that
  slices by cell arithmetic takes fixed-cell; a consumer that
  slices by manifest rects may take either. When a manifest
  names no form, it is fixed-cell.

## 3B. Mount points and collision footprints (spec-declared)

Adopted 2026-12-27 from the same census (§6 C3) — the one clean
delta it found: the manifest carried coordinates and roles, not
per-frame attach geometry.

- **Source** — the spec's per-frame attach block
  (`game-2d-specify-sprite-sets` §2 item 9): `mount_points`,
  a list of named frame-local points {name, x, y} (weapon
  grips, hat seats, attach points), and `collision_footprint`,
  one rect {x, y, w, h} or polygon {points} in frame-local px.
  The assembler **copies, never computes**: declared values
  appear in the manifest exactly as the spec states them, on
  exactly the frames that declare them.
- **Coordinates stay frame-local in both forms.** In the
  trim-strip form a consumer maps a frame-local point p to
  sheet space as sheet_rect.origin + (p − trim_rect.origin);
  the manifest does not rewrite the values, so spec and
  manifest diff directly, value for value.
- **Absence means none.** A frame with no attach block carries
  no attach fields, and no consumer may infer a mount point
  from one frame to its neighbours. An assembler that centres,
  guesses, or derives attach geometry from pixel content has
  invented geometry (SA-7).

## 4. The two proofs

1. **Twin assembly** — assemble twice from the same inputs;
   the two sheets are byte-identical (SHA-256 compared). Any
   nondeterminism (dict order, timestamps in PNG metadata,
   filesystem walk order) is an assembler defect.
2. **Slice round-trip** — slice the sheet by the manifest back
   into frames; every sliced frame's hash equals its source
   frame's hash. This catches off-by-one origins, bleed from a
   neighbouring cell, and resampling, in one pass. In the
   trim-strip form the round-trip is slice-and-offset: slice
   by `sheet_rect`, paste at the trim offset on a cell-sized
   canvas, hash-compare (§3A). Attach data round-trips with
   the pixels: the manifest's `mount_points` /
   `collision_footprint` deep-equal the spec's, frame by
   frame — a value altered in transit fails the proof by
   frame name.

## 5. Scaling law

Nearest-neighbour only, integer factors only, and only at
presentation time (the keeper pack, the terminal arm) — never
inside an assembled sheet. A sheet is stored at 1x. Resampling
filters (LANCZOS, bilinear, bicubic) on pixel art are defects
wherever they appear; one estate skill's README pipeline used
LANCZOS on sprite sheets and the result is the standing
counterexample. Trimming (§3A) is not scaling: pixels are
cropped and moved whole, never resampled — a trim that changes
a pixel's colour, or its position within its rect, is SA-1 by
another name. Size-variant re-exports (the same sheet rebuilt
at smaller pixel sizes) are refused under this law: the sheet
is stored at 1x and presentation scaling is the only scaling
there is (spriteship census C4, refused by the Owner against
this rule, 2026-12-27).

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
- **SA-7 Invented geometry** — mount points or a collision
  footprint in a manifest that the spec does not declare, or
  declared values altered in transit. Attach data is authored
  in the spec or it does not exist; the assembler copies it
  verbatim or the proof fails it by frame name.
- **SA-8 Trim drift** — a trim-strip sheet whose slice-and-
  offset round-trip does not reproduce a source frame: the
  recorded rects are wrong, whatever the sheet looks like.
  The §4 proof catches it; the cure is in the assembler's
  rect arithmetic, never a hand-nudged offset in the manifest.
- **SA-9 Assumed alignment** — a generated set shipped on the
  strength of its prompt anchoring, with no post-assembly
  alignment report (§10). Anchoring measurably does not hold:
  in the census run of record the last row's feet sat 87 px
  higher than the rows above it. An unmeasured set is an
  unexamined set, and it does not ship.

## 7. Worked assemblies

- **Estate tileset form:** 64 tiles at 32x32 into 256x256,
  8x8, row-major by tile id from the spec; manifest carries all
  64 origins; round-trip returns 64 identical tiles.
- **Yusha-form filmstrip (form second-hand, not re-measured):** one row per character loop, columns
  = the spec's frozen frame count, cell = the character's spec canvas;
  the strip is the unit the terminal arms transmit once and
  animate by placement.
- **Vesper worker set:** 4 roles x 8 frames at 32x48 =
  256x192, transparent background, state rows in spec order.
- **Trim-strip variant (form proof of record):** the gate
  fixture set — 6 frames at 32x48 with content at known
  offsets, two frames carrying spec-declared attach data —
  packs by measured rects into a content-width sheet; the
  slice-and-offset round-trip reproduces all 6 frames exactly,
  the attach values land in the manifest verbatim, and the
  same set assembled fixed-cell is byte-identical to the
  pre-trim-strip contract (hatch
  `~/workspace/spriteship-candidates-20261227/gate/`).
- **Alignment gate set (§10):** planted 3-row sets at 32x56 —
  aligned (all offsets 0, PASS), last row 9 px high (row
  reported −9 vs the reference, FAIL), one frame 4 px low
  (+4 against an unmoved row baseline), and a trim-strip
  manifest deriving the same −9 from its rects alone (hatch
  `~/workspace/scenario-candidates-20261227/r7-gate/`).

## 8. Boundary and per-org application

Upstream: frames arrive in-budget
(`game-2d-enforce-palette-budgets`) and on-spec
(`game-2d-specify-sprite-sets`). Material that starts as a
capture rather than finished frames passes through
`game-2d-curate-captured-sequences` first (thinning, tiles-as-frames,
the LOOP-CLOSURE gate); its curation manifest is the intake
record for the frames it hands over. Downstream: sheets feed
`diver-terminal-render-sprites` (terminal arms),
`game-2d-time-terminal-loops` (timing verification against the
manifest), and `game-2d-prepare-keeper-gates`. Assembly quality
is mechanical and provable; whether the art is keeper quality
remains the Owner's eye.

- **shameless (NTRanch):** worker filmstrips + station tilesets
  at 32x32.
- **phlow visualizer + lumen (Qompass):** lane-sprite filmstrips
  at 48x64; tilesets 256x256.
Same contract, both orgs; each sheet's manifest names its
consumer and carries that consumer's content label.

## 9. Production routes — pick the lane by the control needed

Adopted 2026-12-27 from the scenario census (hatch
`~/workspace/scenario-skills-census-20261227/CENSUS.md` §3 R7;
Owner commission the same day), restated against estate lanes.
A set's production route is chosen by the control the set
needs, not by which generator is nearest:

| Control needed | Lane | Alignment standing |
|---|---|---|
| Joint-exact poses, every frame authored | sprite-motion FK rigs (`game-2d-operate-sprite-motion`, Human19/Animal23 frozen to sprite-motion/1); named-part work takes PartRig (`game-2d-build-partrig`) | Frames are data, exact by construction; §10 measurement still reported |
| An identity-locked character across many sets, or a 3D form | lumen sprite factory (parametric build from the keeper foundry spec) | Spec-derived; measurement reported |
| A specific performed motion — a reference capture exists | captured-sequence curation (`game-2d-curate-captured-sequences`, loop-closure gated), or sprite-motion intake/freeze | Measured at curation; re-measured at assembly |
| A looping motion from a still, draft-grade | LTX img2video first+last-frame loop → curate → assemble | Generative frames: the frame sweep and the §10 report are the evidence |
| Bulk grid sets from a general image model | grid-spec generation (wai txt2img), sliced by the grid (SA-2) | Prompt anchoring does not hold alignment; §10 measurement is mandatory before the set ships |
| Finished hand-drawn frames | straight assembly (§1–§4) | Measurement reported; it catches the mis-exported frame |

Whichever lane produced the frames, they arrive here and are
assembled under §§1–4. The route decides how frames are made;
it never changes what assembly owes.

## 10. Alignment is measured, never assumed

Post-assembly, every set's frames are body-box measured with
`scripts/measure_alignment.py` (sheet + manifest in, report
out):

- **Body box** — the bounding rect of a frame's non-background
  pixels (transparent by default; `--key R,G,B` for a keyed
  sheet). In the trim-strip form the recorded `trim_rect` is
  the body box and the offsets derive from the rects; the
  sheet's pixels are not read.
- **Report** — per frame: body box, bottom and centre-x, and
  the offsets of each against its own row's baseline (the
  row's median bottom / centre-x) and the sheet's reference
  baseline (the median of the row baselines). Per row: its
  baseline and its offset from the reference — the row-drift
  figure, which is where generated sets fail (SA-9). A frame
  with no body pixels is reported blank and excluded from
  every baseline, named rather than absorbed.
- **Verdict** — PASS when every offset is within
  `--tolerance` (default 0 px); exit 0/1 carries the verdict,
  exit 2 a named refusal. The report is a pure function of
  its inputs: twin runs are byte-identical.
- **The discipline** — a set from any generative lane does
  not ship without its alignment report (SA-9). A measured
  offset is cured at the frame or the spec — a re-export, a
  spec placement — never by nudging the sheet or the
  manifest (SA-8's rule, applied to baselines). The report
  is filed beside the manifest as `alignment-report.json`;
  the manifest itself is not modified.

Gate of record: planted sets at hatch
`~/workspace/scenario-candidates-20261227/r7-gate/` — an
aligned set reports 0 everywhere (PASS); a set with its last
row planted 9 px high reports that row at −9 against the
reference with within-row offsets 0 (FAIL); a single frame
planted 4 px low reports +4 against an unmoved row baseline;
a trim-strip manifest derives the same −9 with no pixel read;
twin reports byte-identical. 17/17 checks.

## Intake addendum 2026-12-24 — Slice-stack volumes (after §3, The manifest)

Technique adapted clean-room from ply2d (MIT), link intake 2026-12-24. Record: hatch `~/workspace/link-intake-20261224/RECORD.md`.

**Slice-stack volumes.** A slice stack presents a voxel volume as horizontal slices drawn back-to-front with a per-slice vertical offset; rotation is faked by re-slicing or by a pre-rendered turntable cache, never by rotating slices in-plane (that shears). (1) Convert once, at a frozen resolution and palette count, into a slice strip plus a manifest naming slice count, pivot, and offset; the strip and manifest are the asset — the source model is provenance. (2) Shade at conversion time (cel bands + outline + projected shadow baked per slice); a stack that needs runtime lighting is a 3D asset wearing a sprite's clothes — send it to the rig route. (3) Cache rotations as discrete steps and name the step size in the manifest; playback picks the nearest cached step, never interpolates between steps. (4) Articulated stack walkers solve limbs with analytic two-bone IK and a gait phase per leg; foot targets come from the gait, not from keyframed slice swaps.

## Guardrails

- Preconditions: the frozen spec for the job is named — cell geometry or trim-strip form, role/state/frame order, mount points and collision footprints as the spec declares them.
- Forbidden: resampling a frame, ever; deriving geometry from the frames' own bounds instead of the spec; presenting alignment as correct without the measured report.
- Stop conditions: the spec is missing or contradicts the frames supplied — assembly stops and the contradiction is named, rather than a geometry improvised.
- Owner-escalation acts: none by default; changing the frozen spec is the spec owner's act, not this skill's.

## Outputs

- Artefacts: the assembled sheet (fixed-cell or trim-strip form), the assembly manifest (cell or trim/sheet rects, role, state, index, mount points, collision footprints), the twin-assembly hash proof, the slicing round-trip check, and the measure_alignment.py report.
- Homes: the sheet and manifest land at the home the job names; the manifest is the consumer's contract and travels with the sheet.
- Formats: row-major role/state/frame order; per-frame baseline offsets reported against row and sheet references.
- Verification: twin assembly hashes agree, slicing the sheet by the manifest reproduces the frames, and alignment is measured by the bundled script — never assumed.
- Failure output: the off-grid, resampled, or misaligned frame named with its measured offset — never a sheet shipped on a visual once-over.

