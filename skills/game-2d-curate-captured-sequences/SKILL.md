---
name: game-2d-curate-captured-sequences
description: >-
  Curate a captured frame sequence (frames extracted from a video or
  a rendered pass) into an animation set: thin a dense capture to a
  named frame count without dropping named keyframes, author an
  animation as a tileset playback list (tiles-as-frames, repeats
  allowed), and gate the result on the LOOP-CLOSURE check — the
  measured first-to-last frame continuity of an intended loop.
  Emits the selected frames at 1x plus a curation manifest that the
  sheet assembler consumes. Use when animation material starts as a
  capture rather than finished frames, when a loop's seam is
  disputed, or when a tileset's tiles already hold the motion.
  Trigger keywords: captured sequence, frame thinning, loop closure,
  loop seam, tiles as frames, playback list, curation manifest,
  curate-sequence.
metadata:
  category: game-2d
  phi_handling: none
  origin_lane: spriteship-c1-curation-20261227
---

# Curate captured sequences — the stage before assembly

The project assembles *finished* frames
(`game-2d-assemble-sprite-sheets`) and authors motion on rigs. A
capture — frames pulled from a video or a rendered pass — is
neither: it is dense, unordered by any spec, and its loop seam has
never been measured. This skill is the stage that turns a capture
into a set: a frozen curation spec, a deterministic thin, a named
loop-closure gate, and a manifest. It curates and measures; it does
not generate motion, resample frames, or ship video. Captured
material is reference/curation material under the code-as-animation
law (D-1397) — what leaves this stage is deterministic frame data.

Tool of record: `scripts/curate_sequence.py` (Python 3 + Pillow).
Design of record: hatch
`~/workspace/spriteship-candidates-20261227/C1-DESIGN.md`
(adapted from the spriteship census candidate C1, user commission
2026-12-27).

## 1. The curation spec

`captured-curation/1` — canonical JSON, sorted keys, SHA-256 over
the canonical bytes, in the `pixel-sprite-spec/1` freeze discipline
(`game-2d-specify-sprite-sets` §5). It carries: identity (spec id,
consumer, artefact class), the cell size, the source (below), the
keyframe list, the target count, the loop declaration with its
closure bar, optional named sub-anim ranges over the output, and a
residual line. A change is a new spec version with a new hash.

## 2. Sources — order is declared, never inferred

- **frame-sequence** — an explicit ordered `frames` list of file
  names. Capture order comes from the spec, never from filesystem
  walk or filename sorting (assembly failure class SA-5, order
  luck, applies unchanged; a sequence with no declared list is
  CC-5).
- **tileset** — a sheet plus a `playback` list of tile indices in
  playback order, **repeats allowed**. The tiles are the frames;
  this is the authoring form for motion that already exists across
  a tileset, and it costs no generation and no capture.

Every frame (or tile) must match the spec's cell exactly. A frame
at the wrong size is refused by name (CC-1); nothing in this stage
resamples, ever (assembly §5 scaling law).

## 3. Thinning — keyframes are load-bearing

Selection is a pure function of (source length, keyframes, target
count), so two runs select identically:

1. The mandatory set is {first, last} ∪ keyframes.
2. No target (or a target ≥ the source length) means no thinning.
3. A target below the mandatory set is refused (CC-2): a thin that
   drops a named keyframe is a different animation, not a thinner
   one.
4. Otherwise the selection fills by largest-gap bisection — take
   the largest gap between selected indices, add its midpoint,
   repeat — so the kept frames spread evenly between the anchors
   instead of clustering where the capture happened to be dense.

Frames are copied byte-exact at 1x. Thinning never alters a frame;
it only declines to keep some.

## 4. The LOOP-CLOSURE gate

A loop's playback crosses one boundary no interior frame pair
shows: last frame → first frame. The gate measures that boundary.
Over the two endpoint frames' RGBA pixels:

- `mask_diff` — the fraction of the union of opaque pixels whose
  opacity differs between the frames;
- `colour_diff` — the mean per-channel absolute colour difference
  over that union, normalised to [0, 1];
- `closure_error` = 0.5·mask_diff + 0.5·colour_diff.

Identical endpoints read exactly 0.0. The bar is named in the spec
(`loop.closure_bar`; 0.05 when the spec omits it) and recorded in
the manifest beside the reading. If the loop is not intended, the
metric is still measured and the verdict is `not-applicable`. If
the loop **is** intended and the error exceeds the bar, the stage
refuses (CC-4): the manifest is written with verdict FAIL and the
curated frames are withheld. A gate that hands over the goods
anyway is a report, not a gate.

The metric is a pixel metric. It cannot see semantic discontinuity
— a limb teleporting between two pixel-similar poses passes it.
That judgement stays where it belongs: the user's eye at the
keeper gate (`game-2d-prepare-keeper-gates`).

## 5. The curation manifest

Every run emits `curation-manifest.json` (canonical JSON) beside
the output frames — schema in `references/curation-manifest.md`.
In brief: spec id + spec SHA-256; the source block (per-frame
hashes, or the tileset hash + playback list); the selection
(output index → source index and position, keyframe and endpoint
flags, per-frame hash); the loop-closure block (endpoint hashes,
the three metric terms, the bar, the verdict); sub-anim ranges;
and the colour-set digests of inputs and outputs with the count
of colours the thin dropped (recorded, not gated — palette
enforcement is `game-2d-enforce-palette-budgets`).

The manifest is the assembly stage's intake contract: the selected
frames and their order convert mechanically to a
`pixel-sprite-spec/1` loop-inventory entry, and assembly's own
proofs (twin assembly, slice round-trip) run downstream unchanged.
Determinism proof for this stage: two runs on the same spec and
source produce byte-identical manifests.

## 6. Failure classes

- **CC-1 Size drift** — a source frame or tile is not the spec's
  cell size. Refused by name; never resampled to fit.
- **CC-2 Impossible thin** — target count below the mandatory set
  (endpoints + named keyframes).
- **CC-3 Index out of range** — a keyframe, playback entry, or
  sub-anim range names a frame that does not exist.
- **CC-4 Loop-closure failure** — an intended loop whose closure
  error exceeds the spec's bar. Manifest written, frames withheld.
- **CC-5 Undeclared order** — a sequence source with no explicit
  ordered frames list, or a declared frame missing on disk.

## 7. Boundary

Upstream: captures arrive from video ingest or a rendered pass;
video-to-rig measurement (`game-authoring-turn-video-to-rig-animation`)
is the sibling route when the capture should become rig data
instead of frames. Downstream: the curated frames and manifest
feed `game-2d-specify-sprite-sets` (the set's loop inventory) and
`game-2d-assemble-sprite-sheets` (assembly); palette enforcement
and the keeper gate keep their own stages. Sub-anim ranges are
carried in the manifest, not split into separate frame sets —
splitting is spec/assembly work. Onion-skin editing and per-frame
touch-up are editor work, deliberately outside this stage.

Per-org application is the project norm: the technique is
content-neutral; each curation names its consumer and carries that
consumer's content label (shameless / NTRanch, phlow + lumen /
Qompass), and sets never mix labels.
