---
name: game-2d-specify-sprite-sets
description: >-
  Freeze a role-indexed sprite-set specification before pixels are drawn:
  canvas size per role, state and loop inventory with frame counts,
  palette-budget pointer, tileset geometry and the pixel-font block, plus
  optional per-frame attach data (mount points, collision footprints — in spec
  or absent), canonicalised, hash-frozen, byte-identical on re-render.
  Calibrated on SoulQuest (2,218 sprites; canvas figure-class-dependent,
  figures ~31-47 px; loops class-dependent, idles 4-8 frames; shading
  class-banded per hue), Yusha Prototype (characters 64-150 px, tiles 32x32,
  filmstrip sheets, pixel fonts) and the Vesper Isles refinery form (chibi
  workers at station scale, at most 3 tones per hue family). Use when starting
  a sprite set, when set sizes or frame counts are being chosen in prose, or
  reviewing a set drawn before it was specified. Trigger keywords: sprite
  spec, role canvas, frame count, pixel-sprite-spec, freeze the spec, tileset
  geometry, pixel font block.
metadata:
  category: game-2d
  content_label: sfw
  phi_handling: none
  origin_lane: shameless-pixel-skills-20261220
---

# Specify sprite sets — the frozen spec before the first pixel

A sprite set that is drawn before it is specified cannot be gated:
every later argument about size, palette or frame count becomes a
matter of taste because nothing was ever frozen. This skill freezes
the set first, as a `pixel-sprite-spec/1` document — canonical JSON,
sorted keys, SHA-256 over the canonical bytes — and every downstream
skill (palette budget, sheet assembly, terminal timing, keeper gate)
reads the spec, never a conversation.

The technique is content-neutral. The same spec discipline serves
shameless (NTRanch) refinery workers and the phlow visualizer /
lumen (Qompass) lane sprites; the artefacts a set produces inherit
their consumer's content label, and a set never mixes labels.

## 1. The reference bar (census of record, corrected 2026-12-20)

These numbers are the calibration, quoted from measurement of the
reference games — not preferences:

| Fact | Value | Source form |
|---|---|---|
| Sprite population | 2,218 SPRT entries | SoulQuest (full census, GMQOI decode) |
| Canvas | figure-class-dependent: overworld NPC 36x36 (figure ~15x31); player battle 187x128 canvas (figure ~30x47); named-character battle 236x151 - 530x384 | SoulQuest |
| Character figure height | ~31-47 px in the sprite classes | SoulQuest |
| Loop length | all animated: median 8, range 2-120; character animations median 7, common 4-14, attacks to 29; idles 4-8 | SoulQuest |
| Loop timing (asset defaults) | per-sprite playback speed + type in the sprite header: type 0 = frames per second, type 1 = frames per game frame; overworld NPCs all type 0 at 6-15 fps (loop median 0.80 s); battle classes overwhelmingly type 1 at speed 1.0 (loop medians 0.117-0.183 s) — their timing variance lives in frame counts and source-rect duplication, not rate; all-class loop duration median 0.183 s | SoulQuest (Stage 1A extraction, validated 2,218/2,218; runtime per-object overrides not decoded — asset defaults only) |
| Tileset canvas | 256x256 px is an ESTATE default (§3), not a SoulQuest measurement — struck as a census claim 2026-12-20 (see correction note) | — |
| Shading depth | class-dependent max-family tones: overworld ~3, hero 7-12; Agnietta flat subset median 6, p90 22 | SoulQuest + Agnietta (process gauge) |
| Character height envelope | 64-150 px | Yusha Prototype (second-hand — not re-measured by the gauge; treat as unverified) |
| Tile cell | 32x32 px | Yusha Prototype (second-hand, as above) |
| Sheet form | filmstrip (one row per loop) | Yusha Prototype (second-hand, as above) |
| Text | pixel fonts, drawn on the pixel grid | Yusha Prototype (second-hand, as above) |
| Worker form | chibi, station scale | Vesper Isles refinery |
| Worker shading ceiling | at most 3 tones per hue family | Vesper Isles trial |

> **Correction, 2026-12-20 (Owner ruling adopting the process
> gauge):** this table formerly read "Hero canvas 48x64 px",
> "Primary loop length 8-12 frames", "Shading depth 4-6 tones
> per hue family", over a population of 679 sprites. All four
> claims are STRUCK: the population is 2,218 (679 was off by
> 3.3x, source unrecoverable); exactly 3 sprites in the title
> are 48x64 — it is a figure-size class, not the title's
> canvas; loop length and shading are class-dependent, as
> tabled above. The corrected figures are first-hand and
> reproducible (`process-gauge-20261220/data/sq_census.json`,
> `data/gauge.json`). 48x64 remains an estate figure class
> (§3) — it is no longer cited as SoulQuest's canvas.
>
> **Correction, 2026-12-20 (capability loop, Grill 1):** the
> "Tileset canvas 256x256 — SoulQuest" line is STRUCK. The
> finished census contains exactly one 256x256 canvas
> (`__cle_sprSpriteLight`, a lighting sprite) and no tileset
> population at that size; the claim had no population behind
> it — the same failure class as the 679 count. 256x256
> survives only as an estate tileset default (§3). The same
> loop ADDED the loop-timing row above (Stage 1A:
> `data/sq_timing.json`) and the `animation_model`
> declaration (§2 item 8).

An envelope is not a spec. "64-150 px" describes a census of Yusha
characters; a spec names one exact height per role. Writing a range
where a dimension belongs is failure class SS-1 (§6).

## 2. The spec document

`pixel-sprite-spec/1` carries, in order:

1. **Identity** — `spec_id`, consumer (named surface + org),
   artefact class (`fixture` / `construction` / `finished` — the
   class the set's output will honestly carry), spec version.
2. **Canvas table** — one row per role: role id, frame width x
   height in px, states, and the role's silhouette floor (the size
   at which it must still read, checked at 1x).
3. **Loop inventory** — per role and state: loop name, frame count,
   intended fps at delivery scale (the timing skill owns the
   numbers; the spec reserves the counts).
4. **Palette pointer + set palette** — the budget block's
   location and the per-hue tone ceilings (enforcement is
   `game-2d-enforce-palette-budgets`; the spec is where the budget
   is *declared*), AND the set palette (added 2026-12-20,
   process-gauge axis M4): ONE palette declared for the whole
   set, with each role's palette named as a subset of it.
   Shipped sets are built this way — within a SoulQuest
   character's sprite set, 88-100% of frame-0 colours recur
   across the set, drawn from one title palette. A spec that
   declares only per-role palettes, with no shared set palette,
   is incomplete: the keeper gate measures within-set colour
   recurrence against the declaration
   (`game-2d-prepare-keeper-gates`, M4).
5. **Tileset geometry** — cell size, sheet canvas, grid arithmetic
   written out (an estate tileset at 256x256 is 8x8 cells of 32x32,
   or 4x4 of 64x64 — the spec says which; 256x256 is an estate
   default, not a SoulQuest measurement, §1).
6. **Pixel-font block** — glyph cell (8x8 or 8x16 are the estate
   defaults), charset, baseline, and the sheet the glyphs live on.
   Text is a sprite problem; a font chosen after the set is drawn
   will not sit on its grid.
7. **Residual line** — what this spec does not cover, named.
8. **Animation model** — per loop, how its motion is
   represented: `frame-list` (frames as authored, in order —
   the default when the field is omitted) or
   `keyframe-interp` (the PGMMV form: each keyframe carries a
   duration and an interp mode governing the transition OUT
   of it — `step`, `interp` (rotation included), or
   `interp-static-rotation` (rotation posed, never tweened) —
   over the channel list the set animates: tile, offset,
   centre, scale, rotation, flip, alpha, tint). A
   keyframe-interp loop declares its channels and modes in
   the spec; a renderer that flattens it to a frame list
   without recording the conversion has changed the set's
   motion model, which is a spec change (new version, §5).
   The shipped evidence for both models is
   `game-2d-time-terminal-loops` §1a.
9. **Per-frame attach data (optional)** — (added 2026-12-27,
   spriteship census C3) for any frame, an `attach` block:
   `mount_points` — a list of named points {name, x, y} in
   frame-local px, origin at the frame's own top-left (weapon
   grips, hat seats, attach points); and
   `collision_footprint` — one rect {x, y, w, h} or polygon
   {points} in frame-local px. Authored numbers, like every
   other number in the spec: measured or decided by the set's
   author, never derived by a tool from the pixels, and never
   lifted from another set's or a reference game's exports
   without an authoring pass of our own. A frame with no
   attach block has no mount points and no footprint —
   absence means none — and downstream surfaces (the assembly
   manifest, engine adapters) carry declared values verbatim
   or not at all. A set that needs attach data after frames
   exist adds it as a new spec version (§5), with the record
   saying where the numbers came from.

## 3. Role canvas table (worked defaults)

Start from these and deviate only by a named ruling in the spec:

| Role | Canvas | Loops | Notes |
|---|---|---|---|
| Player hero (estate figure class) | 48x64 | idle 8, walk 8, act 8-12 | an estate figure class; shipped SoulQuest figures run ~31-47 px (census §1) — 48x64 is our class, not the title's canvas |
| Large character (Yusha form) | one exact size in 64-150 tall | 8-12 | pick the height; the envelope is not a size |
| Chibi worker (Vesper form) | 32x48 | work 8, wait 8, blocked 1-4, done 4 | station scale; <=3 tones/hue |
| Lane agent (visualizer form) | 48x64 | active 8, wait 8, blocked 1-4, done 4 | state words map to the host's state store |
| NPC / bystander | 32x48 or 48x64 | idle 8 | one canvas per set, never per character |
| Prop / station object | 16x16 or 32x32 | 1-4 | props animate by cell swap, not redraw |
| Tile | 32x32 | — | tileset canvas 256x256 (estate default, §1) unless ruled otherwise |
| Pixel-font glyph | 8x8 or 8x16 | — | charset + baseline frozen with the set |

State inventory for visualizer consumers is not invented per set:
shameless workers and phlow lane sprites both carry the host's
state words (working / waiting / blocked / done, or the lane phases
the visualizer already publishes). A state with no loop and no still
is a spec defect — the renderer will meet it unprepared.

## 4. Frame counts (guidance, not a gate)

Demoted 2026-12-20 (process-gauge axis A5, Owner ruling):
frame count is guidance for choosing a set's counts, never a
keeper gate. Shipped character work spans 3-29 frames by class
(idles 4-8; attacks to 29; all-animated median 8 over a 2-120
range) — a count inside that span carries no quality signal,
and no set passes or fails on it. The spec still freezes one
exact count per loop (§5 discipline is unchanged); what changed
is that the count is a design choice, not a conformance band.

- Primary loops (walk, work, act): **8-12 frames** is the
  usual starting point. Fewer reads as a two-frame rock; more
  is film money spent where the eye cannot cash it at these
  sizes.
- Idle / wait loops: **8 frames** is the usual starting point,
  with a real posture change across the loop (a bob-only idle
  is a failed loop, per the estate's animation discipline —
  posture AND expression move; that failure is about motion,
  not count).
- Accent / reaction: **4-6 frames**, named as an accent in the
  spec so its short count is a decision, not a shortfall.
- Blocked / jammed: a still or a 1-4 frame jitter, named as such.
- A count outside these starting points is recorded in the
  spec as a choice; it needs no ruling line and is not a
  defect.

## 5. Freeze discipline

1. Write the spec as canonical JSON (sorted keys, no comments, no
   trailing whitespace variance).
2. Hash it (SHA-256) and record the hash wherever the set is cited.
3. Render only from the frozen spec. A change is a **new spec
   version with a new hash**, and the record says what changed and
   why — never a silent edit under the same version.
4. Sentinel pair before a set is built on the spec: one spec that
   must pass (complete role table, budget declared, arithmetic
   written out) and one that must refuse (a role with a range for a
   canvas, or no palette pointer). If the refusal case passes
   review, the review is void.
5. Verify by reloading: every number quoted from the spec in a
   record is re-read from the frozen file, never from memory of
   writing it.

## 6. Failure classes

- **SS-1 Range-as-spec** — a census envelope (64-150 px) written
  where one role's exact canvas belongs.
- **SS-2 Mid-set geometry change** — a role's canvas or a loop's
  frame count changes after frames exist, without a new spec
  version.
- **SS-3 Unbudgeted palette** — the spec names colours but no
  per-hue tone ceiling; enforcement downstream has nothing to
  enforce.
- **SS-4 Font-as-afterthought** — text surfaces (labels, signage,
  HUD) designed after the set, off its grid.
- **SS-5 Class inflation** — a spec for placeholder art labelled
  `finished`. The class in the spec is the class the output may
  carry; keeper art is an Owner-eye act, not a spec edit.
- **SS-6 State gap** — a host state word with no loop or still in
  the inventory.
- **SS-7 Invented geometry** — attach data (mount points, a
  collision footprint) written into a spec without an authoring
  source: guessed, centred by default, auto-derived from the
  frame's pixels, or lifted from another set's exports. The
  spec is where geometry is *decided*; a value nobody decided
  is a defect with coordinates. (Added 2026-12-27, spriteship
  census C3; the assembly-side mirror is SA-7 in
  `game-2d-assemble-sprite-sheets`.)

## 7. Boundary

This skill specifies; it does not draw. Composition and light over
the frozen frames are `game-2d-author-pixelcore`'s method; palette
enforcement is `game-2d-enforce-palette-budgets`; a loop whose
frames come from a capture is curated (thinned, loop-closure
gated) by `game-2d-curate-captured-sequences` before its count is
frozen here; assembly is
`game-2d-assemble-sprite-sheets`; playback timing is
`game-2d-time-terminal-loops`; the Owner-eye pack is
`game-2d-prepare-keeper-gates`.

One collision is scoped explicitly: pixelcore's pixel law 2
("no sprite sheets, no pre-drawn bitmaps") governs its
*composition route* — a pasted bitmap must not substitute for
composed frames. It does not bar this programme's deliverable
form: a sheet here is the *emission and assembly* of frames that
were themselves authored against a frozen spec, and the law's
target (pasted art carrying painted light) is refused by the
spec's provenance fields, not by refusing sheets. A lane that
reads law 2 as a ban on filmstrips has misread its scope.

A spec conforming to this skill is
a floor, not a quality claim: whether the rendered set is *good*
is the Owner's eye at the keeper gate, and no spec field may be
worded to pre-empt that verdict.

## Per-org application

- **shameless (NTRanch):** workers at station scale (32x48 worked
  form), state words from the refinery idiom (working / starved /
  jammed / shift-done mapped to the host's store), <=3 tones per
  hue family.
- **phlow visualizer + lumen (Qompass):** lane sprites at 48x64
  (the estate figure class), state words from
  `phlow-lanestatus`, tone ceilings per the class bands
  (`game-2d-enforce-palette-budgets` §2: hero ≤8, overworld ≤4).
Both applications are the same spec schema; only the canvas table
and budget ceilings differ, and each set's spec names its consumer.

## Guardrails

- Preconditions: the reference bar is read first (the census of record), and the set's consumer and content label are named before any canvas or count is chosen.
- Forbidden: drawing pixels before the spec is frozen; choosing set sizes or frame counts in prose instead of the spec document; wording any spec field to pre-empt the Owner's keeper verdict; mixing content labels inside one set.
- Stop conditions: a size or count is being decided that the spec does not carry — specification stops until the field exists in the document and the document is re-frozen.
- Owner-escalation acts: none by default; whether the rendered set is good is the Owner's eye at the keeper gate — a conforming spec is a floor, never that verdict.

## Outputs

- Artefacts: the frozen pixel-sprite-spec/1 document — canvas size per role, state and loop inventory with frame counts, the palette-budget pointer, tileset geometry, the pixel-font block, and optional per-frame attach data (mount points, collision footprints — in spec or absent).
- Homes: the spec lands at the home the job names and is the single source every downstream skill (palette budget, assembly, timing, keeper gate) reads — never a conversation.
- Formats: canonical JSON, sorted keys, SHA-256 over the canonical bytes; a change is a new frozen version, not an edit in place.
- Verification: re-rendering the canonical form reproduces the same hash byte-identically; downstream skills cite the spec's hash, not its prose summary.
- Failure output: the field the spec cannot yet state named as the residual — never a set started on an unfrozen or partial spec.

