---
name: game-motion-freeze-recorded-motion
description: >-
  Freeze recorded motion into deterministic spec form with the
  motion-freeze tool: video frame tracks (webm/mp4 — the frame
  sequence and timing a recording actually plays) and Spine
  skeleton JSON timelines (bones, slots, deform, IK, transform,
  path, events, draw order) are harvested into canonical
  recorded-motion/1 documents — integer-quantised, SHA-256
  freeze-hashed, with provenance (source artefact, its hash,
  track identity, content label) — under the  frozen-spec
  discipline: twin freeze and twin render byte-identical, and a
  fidelity check against the recording before the freeze is
  called landed. Use when a title's motion exists as recorded
  content (Ren'Py/Electron video loops, Spine staged variants)
  and must enter the collection's frozen-spec animation pipeline
  instead of being re-authored or left censused-only, and when
  deciding harvest-vs-re-author for a motion class. Do NOT use
  for code-authored clips (motion-clip/2's authoring route),
  tracked pose vectors (sprite-motion/1 —
  game-2d-operate-sprite-motion), part-rig data (sprite-part/1
  — an external guide), or pose estimation from video (the
  detector weights are licence-blocked project-wide; the freezer
  freezes frame tracks, not inferred poses). Trigger keywords:
  recorded motion, freeze harvest, motion-freeze,
  recorded-motion/1, reference-to-freeze, video loop freeze,
  Spine freeze, frame track,  intake.
---

# Recorded-motion freeze harvest

The project's animation doctrine () consumes frozen,
hashed, deterministic spec — but recorded motion (the motion
that exists only as a recording: video loops, Spine timelines
shipped in a title) historically had no intake: it was
censused and left behind while mechanisms were adapted around
it (gap register , the authoring machine
`records/`; audit of
record `records/`
§1b "Recorded-motion never frozen"). This skill is the
harvest procedure; the tool is **`motion-freeze`**.

**Content label:** `sfw` — a format and mechanism skill; the
mechanism is content-neutral. Every frozen spec carries its
source's label in its provenance block (`--label sfw|nsfw` is
required at freeze time), and per-title content
determinations stay in the title's own record. A frozen spec
is pre-authoring tooling output: it names no engine and is
admitted to an engine tree only through that engine's own
label gate, per the engine separation doctrine.

## The tool

`motion-freeze` 0.1.0 — project Rust, edition 2024, std-only
(in-crate SHA-256 and JSON). Source : the authoring machine
`records/` (build record:
`records/`). It shells to
ffmpeg/ffprobe (the project's media tools) for the video form
only. Verbs:

| Verb | Act |
|---|---|
| `freeze-video <file> --label <l> -o <spec>` | Freeze a video frame track |
| `freeze-spine <file.json> --label <l> -o <spec>` | Freeze Spine JSON timelines |
| `render <spec> -o <out>` | Deterministic render of the frozen spec; prints its SHA-256 |
| `verify-video <spec> <source>` | Fidelity: re-probe the source, compare frame table |
| `verify-spine <spec> <source.json>` | Fidelity: sample source vs frozen on the render grid |
| `inspect <spec>` | Summary + freeze-hash revalidation (tamper refusal) |

Dual usability: the same operations are the crate's library
functions (`motion_freeze::video`, `::spine`, `::spec`); the
CLI is the hand surface. Refusals are named, never clamps.

## Forms covered — and not covered

**Covered:**
- **Video frame tracks** (webm, mp4, any ffmpeg-readable
  video): the frozen spec carries the stream facts (codec,
  dimensions, timebase) and the full frame table — per frame:
  pts and duration in timebase ticks, and the decoded frame's
  MD5 (ffmpeg `framemd5`). This is the motion data a
  frame-sequence player consumes: which frame, when, for how
  long, byte-identified.
- **Spine skeleton JSON** (3.8 / 4.x text export): every
  animation's timelines — bones (rotate / translate / scale /
  shear), slots (attachment as stepped text, rgba from the hex
  colour), deform vertex tracks, IK and transform constraint
  tracks, path sub-timelines, events and draw order (stepped
  text). Curves are preserved: linear, stepped, and bezier
  (control points quantised at 1e-7).

**Not covered (named, not silent):**
- **Pose/skeletal content inferred from video.** The freezer
  freezes the frame track; turning pixels into pose vectors
  is the sprite-motion intake's candidate route, and its
  detector weights are licence-blocked. A video freeze is
  never described as a pose freeze.
- **Spine binary `.skel`** and **Spine data sealed inside
  Unity bundles** (the AURA holdings' 23 skeletons live
  there): harvesting them needs the Unity-payload → Spine
  JSON export leg first; until it exists, those skeletons
  are named unharvested, not approximated.
- **Live2D `.motion3.json`** — not censused in the corpus of
  record; not covered.
- Anything already frozen (`sprite-motion/1`,
  `motion-clip/2`, `sprite-part/1`, `facecurves/1`): those
  are specs, not recordings; the freezer is not their route.

## The frozen form: recorded-motion/1

One canonical JSON document per recording. All numbers are
integers — times in microseconds (Spine) or stream-timebase
ticks (video), scalar values in milli-units (×1000), bezier
control points in 1e-7 units; quantisation is round-half-even.
The document carries: format + kind, provenance
(`harvested_by`, `label`, `source_name`, tool facts),
source identity (byte count + SHA-256), the track data, and
a `freeze` field = SHA-256 of the canonical payload. No
wall-clock, no randomness, no host paths beyond the source
file's name — a freeze is reproducible byte-for-byte on any
host (proven cross-host at the build gate: the authoring machine and the workstation
produced the identical freeze hash for the same specimen).

## Procedure

1. **Census the recording first.** Identify the form and the
   container: loose file, zip member, asar member, Unity
   bundle. Extract specimens by the container's own route
   (zip listing, asar header walk) and hash the extracted
   artefact — the hash is the provenance anchor. A recording
   still sealed in a bundle is a census result, not a freeze
   candidate.
2. **Decide harvest vs re-author** (§ below) and record the
   decision in the title's record.
3. **Freeze** with the source's content label. A refusal is
   cured at the source data or named in the record — never
   routed around.
4. **Twin-freeze**: freeze again to a second file; the two
   documents must be byte-identical (`cmp`). Any difference
   is a determinism defect in the tool, not a specimen quirk.
5. **Render twice** from the frozen spec; byte-identical,
   and record the render SHA-256.
6. **Fidelity check** against the recording (§ below). The
   freeze is not landed until the fidelity line is written
   with measured numbers.
7. **File the spec with its provenance** in the title's
   programme home beside the census that named the
   recording; the spec's own `freeze` hash is its identity
   in every later citation.

## Fidelity law

Pre-state the metric and tolerance **before** running; report
measured values; never move the tolerance after seeing them.

- **Video**: metric = per-frame pts delta (ticks) and
  decoded-frame MD5 equality against a fresh probe of the
  source. Tolerance: **0 ticks, all frames equal** — the
  freeze is a transcription, so any delta is a defect.
- **Spine**: metric = max |error| over all numeric track
  components, sampled on the render grid (8333 µs, 1/120 s)
  evaluating the unquantised source model against the frozen
  tracks; stepped-text components (attachments, events, draw
  order) must match exactly at every sample. Pre-stated
  tolerance: **0.002 source units** (milli quantisation
  contributes ≤0.0005 per key, bezier control quantisation
  ≤0.0002 at the largest segment deltas, time quantisation
  the remainder at realistic slopes). A measured value above
  tolerance fails the freeze: report it, do not re-freeze at
  a coarser grid to make it pass.

## Harvest vs re-author — the decision

Harvest when the recorded motion **is** the artefact of
record: a shipped loop whose exact frames/timing are the
title's content, a Spine performance authored in the
original tool. Re-author when the motion is a *reference*
for a project-native performance (the pipeline's
code-authored route owns it), or when the recording's form
is not covered — then the honest output is the named gap,
not a substitute freeze. When in doubt, census and record;
a freeze can be taken later from the same hash-anchored
specimen, but a re-authoring decision taken silently loses
the recording's provenance.

## Failure classes

- FC-1 **Pose overclaim** — describing a video frame-track
  freeze as frozen pose/skeletal motion (§ Forms).
- FC-2 **Tolerance drift** — restating the fidelity
  tolerance after measuring, or re-gridding to pass.
- FC-3 **Unanchored specimen** — freezing a file whose
  extraction route and hash were not recorded first; the
  provenance block is then fiction.
- FC-4 **Sealed-source shortcut** — approximating bundle-
  sealed Spine data (or any sealed form) instead of naming
  it unharvested.
- FC-5 **Label laundering** — freezing under the wrong
  content label, or admitting a frozen spec into an engine
  tree past that engine's label gate.
- FC-6 **Single-run trust** — landing a freeze without the
  twin-freeze / twin-render identity and the fidelity line.
