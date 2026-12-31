---
name: game-2d-prepare-keeper-gates
description: >-
  Prepare the keeper gate for pixel-art work: the verdict pack
  the Owner's eye actually judges — judged-size stills at native
  1x and nearest-neighbour enlargement, the sheet and its hashes,
  a side-by-side panel against the reference bar's numbers, the
  mechanism-check table (spec conformance, palette counts, loop
  closure, twin-render identity), every frame captioned with its
  class (fixture / construction / finished), and a residual line
  — with the verdict block left blank for the Owner. Use when a
  sprite set is ready to be shown for a keeper decision, when a
  candidate is being presented on the strength of its metrics,
  or when a visual claim needs its evidence pack assembled.
  Trigger keywords: keeper gate, verdict pack, judged-size
  stills, side-by-side reference, Owner eye, class caption,
  keeper verdict preparation.
metadata:
  category: game-2d
  content_label: sfw
  phi_handling: none
  origin_lane: shameless-pixel-skills-20261220
---

# Prepare keeper gates — the pack the Owner's eye judges

In this estate a visual candidate is keeper only when the Owner
says so, looking at it. Numeric gates are a floor: they can prove
a sprite set is on-spec, in-budget, closed and deterministic —
they cannot prove it is good, and the estate's record carries
candidate after candidate whose numbers passed and whose eye
verdict failed. This skill prepares the evidence for that
verdict and scrupulously does not deliver one. Its patterns are
folded from the estate's existing keeper practice — the f3d
verdict packs (captioned class chips, hash-pinned captures), the
pixel post-chain's activation rule (captioned fixture /
construction / finished stills; "the Owner's eye, not a hash,
carries the quality verdict"), and the character-art keeper
chain — the gate order itself (human read at deployment size
first, structural audits second, numeric measurements as sanity
floors, never the primary verdict) is
`game-character-produce-character-art`'s Stage 3 order, adopted
verbatim — specialised here to pixel work at terminal scale.

## 1. The pack (all parts, or it is not a pack)

1. **Identity block** — set name, consumer, spec id + spec
   SHA-256, sheet SHA-256, date, authoring lane. Every artefact
   in the pack is hash-named; a still without its sheet's hash
   is an orphan.
2. **Judged-size stills** — every role at **native 1x** (the
   size the audience gets) and at an integer nearest-neighbour
   enlargement (4x is the estate default for 32-48 px sprites),
   on the delivery background (terminal-dark for terminal
   surfaces). Enlargement is nearest-neighbour only; a smoothed
   preview is a misrepresentation (failure KG-3).
3. **Played loop** — for animated sets, the loop as the
   delivery surface plays it: a phone-playable clip (MP4,
   H.264/yuv420p) or the terminal capture, at delivery size,
   with the timing table from `game-2d-time-terminal-loops`
   beside it.
4. **Side-by-side reference panel** — the candidate still next
   to the reference bar stated as numbers (SoulQuest: 2,218
   sprites, figures ~31-47 px in the sprite classes, class
   tone bands — overworld ~3 / hero 7-12 max-family tones;
   Yusha 64-150 px / 32x32 tiles, second-hand; Vesper <=3
   tones) and, where an estate-owned reference capture exists
   and its record permits display, the reference still itself
   at the same scale. Numbers always; borrowed pixels only
   with provenance.
5. **Mechanism-check table** — the floor, labelled as the
   floor: spec conformance (geometry arithmetic), palette
   counts per family vs the class-band budget (declared-set
   exclusion applied, skin as bookkeeping —
   `game-2d-enforce-palette-budgets` §1-§2), loop closure
   deltas and the anchor path (closure ≤1 px, per-step
   ≤1 px), hold variance (distinct hold lengths, longest
   hold, unique frames vs slots), twin-render byte-identity
   (two hashes, equal), assembly round-trip result, and the
   craft-distance rows M1-M4 (§1a). Each row: check, expected,
   measured, pass/fail. No row may be worded as a quality
   claim. The transition-magnitude ratio appears in this
   table as a DIAGNOSTIC row only (advisory 2.5, no pass/fail
   — demoted 2026-12-20, gauge axis A3: shipped loops run
   1.01-11.71). Silhouette IoU, where a pack uses it, is a
   LOCAL-FORM guard for same-canvas rosters (our visualizer
   and presentation forms), labelled as such — it is not a
   shipped-work standard and no pack may present it as one
   (gauge axis A6: shipped titles separate characters by
   canvas, costume and palette; no shipped distribution
   exists to calibrate it against).
6. **Class captions** — every frame and still captioned with
   its class: **fixture** (a test artefact), **construction**
   (real pipeline output, not keeper art), **finished** (only
   after an Owner keeper verdict on this exact artefact).
   Quality language ("crisp", "fluid", "polished") attaches
   only to finished-class frames.
7. **Residual line** — what the set still cannot do, what was
   not checked, what remains open. A pack without a residual
   line is incomplete by definition.
8. **Verdict block — blank.** PASS / REVISE / REJECT, date,
   and the Owner's words, to be filled by the Owner alone.

## 1a. The craft-distance rows M1-M4 (added 2026-12-20)

Adopted by Owner ruling from the process gauge: the four axes
where the clean-room product measurably differed from shipped
sprite work while every previously gated axis passed. They are
mechanism rows like the rest of §1a — floors with numbers, not
quality claims; the verdict remains the Owner's eye. Reference
implementation of record: the gauge's instrument
(`process-gauge-20261220/scripts/gauge_lib.py` +
`measure_all.py`, data in `data/gauge.json`); a pack's numbers
must come from that instrument or a line-for-line equivalent.

- **M1 Per-step motion energy** — per loop, the median
  per-step changed-pixel count as a percentage of the figure's
  opaque pixels (cyclic, wrap included). Floors, split by
  motion class (re-struck 2026-12-20, capability loop
  Decision D-6): idle / wait loops **≥4%**; act / work loops
  **≥10%**; locomotion loops (walk, run — full-body travel)
  **≥20%**. Provenance: shipped SoulQuest loops run from 4.5%
  (quiet idle, Villager_Idle median) through 58-81% (walks —
  the locomotion class the 20% floor is struck from). The
  earlier single ≥20% active floor is struck: applied to
  act/work loops it failed the programme's own workers'
  working loops at their measured low end (12-51% on this
  instrument) — a floor must separate shipped work from
  idling, not fail shipped-class work. The act/work floor of
  10% sits below the workers' 12% low end and above the
  quiet-idle band; the iteration-2 cast's act loops
  (4.5-12.3%) still fail it at their low end, which matches
  the Owner's eye verdicts on that set's motion.
- **M2 Ramp hue-shift** — per character, the hue travel
  (degrees, circular range) along the principal ramp: the
  largest hue family ramp with ≥3 tones, tones ordered by
  value. Gate: **≥15°** on the principal ramp. Provenance:
  shipped SoulQuest player main ramps shift 17-28° (ramps
  lean into neighbouring families — cooler shadows, warmer
  lights); the iteration-2 product's ramps shifted 0.8-14.8°,
  mostly ≤5° — near-pure value ramps. 15° sits just below the
  shipped main-ramp minimum (17.4°) and above every product
  main ramp measured; minor ramps are reported, not gated.
- **M3 Detail density** — mean 4-connected same-colour cluster
  size (opaque pixels / cluster count), per frame, median
  across the loop. Class bands: hero class **≤7 px**,
  overworld / worker class **≤5 px**, scene class **≤8 px**
  (whole-cell; added 2026-12-20, capability loop Decision
  D-3), presentation class (96×128) **≤34 px** (figure-only;
  added 2026-12-21, Owner ruling — derivation below).
  Provenance: shipped SoulQuest hero sample 2.8-6.9 px,
  overworld 4.4-4.8 px; shipped scene stills (Owner reference
  corpus, Tier S) 3.69-8.17 px whole-cell — the scene band
  gates at that shipped maximum, like the others. The
  iteration-2 product measured 11.3-21.1 px — flat masses
  3-5x coarser than shipped work at comparable canvas; the
  iteration-3 scene-lets measured 26.30-43.77 px whole-cell
  against the scene band. The bands gate at the shipped
  maximum: inside shipped reality, never stricter than it.
  Presentation-band derivation (2026-12-21, record:
  keeper seat `M3-RESCALE-20261221.md`): M3 is an area
  quantity, so the hero sample's per-sprite loop-medians
  transfer to the presentation figure height (124 px,
  measured on the iteration-4 figure layer) by the square
  of the height ratio — T = M3 × (124/h)² per sprite:
  Bedivere 5.05 @48 → 33.70 (the maximum), player sprites
  20.60-24.20, Belenus 17.40, Morrigan 5.46; ceiling =
  ceil(33.70) = 34. The area law was validated directly on
  shipped work (SwordIdle frame 0 upscaled to height 124
  reads 26.15 vs 26.19 predicted). Falsifiers, run: the
  iteration-2 cast upscaled ×2 to this class reads
  42.86-85.30 (fails on all five), and shipped work
  palette-collapsed to 6 tones reads 40.45 (fails); the
  unmodified control reads inside. Tier H was measured and
  struck nothing: its stills are smoothed transcodes whose
  cluster structure does not survive size transfer
  (rescaled readings 1.32-1.55 measure quantize banding,
  not native craft) — the band rests on the exact-native
  gauge sample, the same sample that struck ≤7, whose
  strike this method reproduces exactly (ceil(6.86) = 7).
- **M4 Shared-palette reuse** — two rows. (a) Subset
  conformance: every tone a role uses belongs to the set
  palette declared in the spec (`game-2d-specify-sprite-sets`
  §2 item 4) — exact, no tolerance. (b) Within-set
  recurrence: within each character's sprite set, the share
  of frame-0 colours that recur across the character's set —
  gate **≥85%**. Provenance: shipped SoulQuest within-set
  recurrence is 88-100% (one title palette, per-character
  subsets); the iteration-2 cast declared no set palette at
  all — five independent palettes sharing 31-42% across
  characters. 85% sits just below the shipped within-set
  minimum (88.2%).

**Scene-class M1 (diagnostic row, added 2026-12-20,
capability loop Decision D-3).** At scene class, per-step
motion energy is reported, never floored: the pack tables
the loop's median per-step changed-pixel count as a
percentage of the canvas AND of opaque pixels, its
unique-frame count, and the shipped scene distribution
beside them (Owner reference videos: median 18-22% of frame
per unique step over 105-396 unique frames; within-scene
game-capture segments 6.15%). A floor struck from that
distribution would punish a 16-frame loop for its frame
count rather than its motion; the distance is stated and
the Owner's eye judges it. Scene ramps under M2: shifting
ramps in shipped scenes run ~6-29°; the principal-ramp gate
applies as written, and non-shifting ramps are reported,
not gated.

## 1b. Dropped axes (struck 2026-12-20, gauge axes A6-A8)

Named here so no future pack resurrects them as gates:

- **Single-pixel cluster share** — DROPPED as a quality axis.
  Shipped work 33-57%, product 23-60%, exact-native
  references ~50%: total overlap, no discrimination; the
  instrument counts detail (eyes, sparkles, glyphs) as noise.
  It may return only as a renderer-bug sentinel under a true
  stray-pixel definition (a colour used once, isolated, not
  part of a feature), if that is ever instrumented.
- **Deformation index at sprite class** — DROPPED as an
  instrument. Translation-residual index: shipped 0.08-0.61,
  product 0.02-0.52 — no discrimination at sprite class. The
  underlying property (continuous deformation) is real but
  lives at scene scale in the reference videos; no sprite-
  class instrument measures it honestly.
- **Silhouette IoU as a shipped-work standard** — its
  CALIBRATION CLAIM is dropped (see §1b): the axis survives
  only as a local-form guard for same-canvas rosters.

## 2. Presentation discipline

- **One element at a time** when the decision is about an
  element: the role under judgement large, the rest of the set
  present but subordinate. A wall of sprites is a way to not
  see any of them.
- **Phone-readable** — the pack renders on the Owner's phone:
  stills as PNG, clips as MP4 with faststart, no format that
  needs a desktop tool to open.
- **Contested traits go to the eye explicitly** — identity,
  expression, readability at 1x: named in the pack as the
  questions the verdict is answering, per the character-art
  discipline (the Owner's eye decides contested traits;
  deterministic repair is preferred over regeneration after).
- **The agent's summary of the pack states mechanism facts
  only** — counts, hashes, deltas — and stops. The first
  quality adjective in the record is the Owner's.

## 3. Sentinel discipline

Before a pack template is trusted, run it on two known cases:
a set the Owner has already rejected on sight (the pack must
present it without softening — its mechanism rows may pass;
the pack must still not call it anything but what it is) and a
set already keeper-approved (its finished caption traces to
the recorded verdict, not to the pack author's confidence).
A template that upgrades either one's class is void.

## 4. Failure classes

- **KG-1 Verdict theft** — any agent-authored quality verdict,
  adjective, or pre-filled verdict block. The pack prepares;
  the Owner decides.
- **KG-2 Proxy promotion** — a mechanism row (palette pass,
  closure pass, hash match) presented as evidence the art is
  good. Rows are floors; the pack says so on the table itself.
- **KG-3 Smoothed preview** — non-nearest scaling anywhere in
  the stills or clip.
- **KG-4 Class drift** — construction art captioned or
  described with finished-class language.
- **KG-5 Orphan still** — an image in the pack with no hash
  line back to its spec and sheet.
- **KG-6 Missing residual** — no residual line, or a residual
  line that names only trivia while a known gap (an unchecked
  terminal arm, an unplayed loop) stands unlisted.

## 5. Worked pack outline (construction proof of record)

The programme's own proof pack is this skill's worked example:
two frozen specs (shameless refinery workers 32x48, phlow lane
sprites 48x64), twin-rendered sheets with equal hashes across
runs, still boards captioned CONSTRUCTION at 1x and 4x, a
metrics table (frame geometry, tone budgets, opaque counts) —
and no verdict claimed anywhere in it. Its class is
construction; keeper art for either consumer remains an
Owner-gated commission after the verdict.

## 6. Boundary and per-org application

Upstream skills feed the pack: spec
(`game-2d-specify-sprite-sets`), palette
(`game-2d-enforce-palette-budgets`), assembly
(`game-2d-assemble-sprite-sheets`), timing
(`game-2d-time-terminal-loops`). This skill is the last step
before the Owner and the first step after: a REVISE verdict
routes repairs back to the named upstream skill, and the
repaired set returns as a new pack with new hashes — never as
an edited pack under the old identity.

- **shameless (NTRanch):** refinery worker packs; the stage's
  management-layer idiom frames the side-by-side panel.
- **phlow visualizer + lumen (Qompass):** lane-sprite packs for
  the fleet visualizer; SFW surfaces throughout.
The pack format is identical across orgs; the artefacts inside
carry their own consumer's label and are never mixed in one
pack.

## Guardrails

- Preconditions: the candidate set is frozen (spec, sheet and hashes fixed) and its upstream gates (spec conformance, palette counts, loop closure, twin-render identity) have run before a pack is assembled.
- Forbidden: delivering a verdict — the pack prepares the Owner's decision and leaves the verdict block blank; presenting a candidate on its metrics alone; showing a frame without its class caption (fixture / construction / finished); editing a pack after a REVISE verdict under the old identity.
- Stop conditions: any pack part is missing (stills, sheet and hashes, side-by-side panel, mechanism-check table, residual line) — it is not a pack, and the presentation stops until the part exists.
- Owner-escalation acts: the keeper verdict itself is the Owner's act; this skill's escalation is the pack, complete, with its residual line — nothing is pre-decided for him.

## Outputs

- Artefacts: the verdict pack — judged-size stills at native 1x and nearest-neighbour enlargement, the sheet and its hashes, a side-by-side panel against the reference bar's numbers, the mechanism-check table, every frame captioned with its class, a residual line, and the verdict block left blank.
- Homes: the pack lands at the home the presenting job names, complete as one artefact; a repaired set returns as a new pack with new hashes.
- Formats: stills at judged size (no resampling that flatters); hashes quoted from the artefacts themselves; the panel compares against the reference bar's numbers, not adjectives.
- Verification: every pack part is present and its hashes re-read from the artefacts at presentation time; sentinel discipline is applied to the pack's own claims.
- Failure output: the missing or failing pack part named — never a partial pack presented as a verdict-ready one.

