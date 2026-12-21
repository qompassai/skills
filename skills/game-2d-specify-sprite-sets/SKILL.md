---
name: game-2d-specify-sprite-sets
description: >-
  Freeze a role-indexed sprite-set specification before any pixels
  are drawn: canvas size per role, state and loop inventory with
  frame counts, palette-budget pointer, tileset geometry and the
  pixel-font block, all canonicalised and hash-frozen so the set can
  be rendered, assembled and re-rendered byte-identically. Calibrated
  on the project's reference census — SoulQuest (hero 48x64, loops
  8-12 frames, tilesets 256x256, flat shading 4-6 tones per hue),
  Yusha Prototype (characters 64-150 px, tiles 32x32, filmstrip
  sheets, pixel fonts) and the the reference game refinery form (chibi
  workers at station scale, at most 3 tones per hue family). Use
  when starting a sprite set for a game, visualizer or terminal
  surface, when a set's sizes or frame counts are being chosen in
  prose, or when reviewing a set that was drawn before it was
  specified. Trigger keywords: sprite spec, sprite-set specification,
  role canvas, frame count, pixel-sprite-spec, freeze the spec,
  tileset geometry, pixel font block.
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
the tool  refinery workers and the phlow visualizer /
lumen (Qompass) pass sprites; the artefacts a set produces inherit
their consumer's content label, and a set never mixes labels.

## 1. The reference bar (census , 2026-12-20)

These numbers are the calibration, quoted from measurement of the
reference games — not preferences:

| Fact | Value | Source form |
|---|---|---|
| Hero canvas | 48x64 px | SoulQuest |
| Primary loop length | 8-12 frames | SoulQuest |
| Tileset canvas | 256x256 px | SoulQuest |
| Shading depth | 4-6 tones per hue family | SoulQuest |
| Character height envelope | 64-150 px | Yusha Prototype |
| Tile cell | 32x32 px | Yusha Prototype |
| Sheet form | filmstrip (one row per loop) | Yusha Prototype |
| Text | pixel fonts, drawn on the pixel grid | Yusha Prototype |
| Worker form | chibi, station scale | the reference game refinery |
| Worker shading ceiling | at most 3 tones per hue family | the reference game trial |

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
4. **Palette pointer** — the budget block's location and the
   per-hue tone ceilings (enforcement is
   `game-2d-enforce-palette-budgets`; the spec is where the budget
   is *declared*).
5. **Tileset geometry** — cell size, sheet canvas, grid arithmetic
   written out (a 256x256 SoulQuest tileset is 8x8 cells of 32x32,
   or 4x4 of 64x64 — the spec says which).
6. **Pixel-font block** — glyph cell (8x8 or 8x16 are the project
   defaults), charset, baseline, and the sheet the glyphs live on.
   Text is a sprite problem; a font chosen after the set is drawn
   will not sit on its grid.
7. **Residual line** — what this spec does not cover, named.

## 3. Role canvas table (worked defaults)

Start from these and deviate only by a named ruling in the spec:

| Role | Canvas | Loops | Notes |
|---|---|---|---|
| Player hero (SoulQuest form) | 48x64 | idle 8, walk 8, act 8-12 | the reference hero geometry |
| Large character (Yusha form) | one exact size in 64-150 tall | 8-12 | pick the height; the envelope is not a size |
| Chibi worker (the reference game form) | 32x48 | work 8, wait 8, blocked 1-4, done 4 | station scale; <=3 tones/hue |
| Pass agent (visualizer form) | 48x64 | active 8, wait 8, blocked 1-4, done 4 | state words map to the host's state store |
| NPC / bystander | 32x48 or 48x64 | idle 8 | one canvas per set, never per character |
| Prop / station object | 16x16 or 32x32 | 1-4 | props animate by cell swap, not redraw |
| Tile | 32x32 | — | tileset canvas 256x256 unless ruled otherwise |
| Pixel-font glyph | 8x8 or 8x16 | — | charset + baseline frozen with the set |

State inventory for visualizer consumers is not invented per set:
the tool workers and phlow pass sprites both carry the host's
state words (working / waiting / blocked / done, or the task phases
the visualizer already publishes). A state with no loop and no still
is a spec defect — the renderer will meet it unprepared.

## 4. Frame counts

- Primary loops (walk, work, act): **8-12 frames**. Fewer reads as a
  two-frame rock; more is film money spent where the eye cannot
  cash it at these sizes.
- Idle / wait loops: **8 frames** with a real posture change across
  the loop (a bob-only idle is a failed loop, per the project's
  animation discipline — posture AND expression move).
- Accent / reaction: **4-6 frames**, named as an accent in the spec
  so its short count is a decision, not a shortfall.
- Blocked / jammed: a still or a 1-4 frame jitter, named as such.
- A count outside these bands needs a ruling line in the spec
  naming the reference or reason. Unnamed exceptions are defects.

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
  carry; keeper art is an user-eye act, not a spec edit.
- **SS-6 State gap** — a host state word with no loop or still in
  the inventory.

## 7. Boundary

This skill specifies; it does not draw. Composition and light over
the frozen frames are `game-2d-author-pixelcore`'s method; palette
enforcement is `game-2d-enforce-palette-budgets`; assembly is
`game-2d-assemble-sprite-sheets`; playback timing is
`game-2d-time-terminal-loops`; the user-eye pack is
`game-2d-prepare-keeper-gates`.

One collision is scoped explicitly: pixelcore's pixel law 2
("no sprite sheets, no pre-drawn bitmaps") governs its
*composition route* — a pasted bitmap must not substitute for
composed frames. It does not bar this programme's deliverable
form: a sheet here is the *emission and assembly* of frames that
were themselves authored against a frozen spec, and the law's
target (pasted art carrying painted light) is refused by the
spec's provenance fields, not by refusing sheets. A pass that
reads law 2 as a ban on filmstrips has misread its scope.

A spec conforming to this skill is
a floor, not a quality claim: whether the rendered set is *good*
is the user's eye at the keeper gate, and no spec field may be
worded to pre-empt that verdict.

## Per-org application

- **the tool :** workers at station scale (32x48 worked
  form), state words from the refinery idiom (working / starved /
  jammed / shift-done mapped to the host's store), <=3 tones per
  hue family.
- **phlow visualizer + lumen (Qompass):** pass sprites at 48x64
  (SoulQuest hero geometry), state words from `phlow-lanestatus`,
  4-6 tones per hue family.
Both applications are the same spec schema; only the canvas table
and budget ceilings differ, and each set's spec names its consumer.
