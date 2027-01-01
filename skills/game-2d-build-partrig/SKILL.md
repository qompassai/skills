---
name: game-2d-build-partrig
description: >-
  Build sprite animation with PartRig, the project's code-driven
  part-rig family: a character as ~56–60 named parts drawn from a
  uniform UV-cell sheet (PartSheet), posed by sparse phase
  keyframes carrying ease, local TRS and integer UV cells
  (PartClip, absolute and additive tracks), plus numbered still
  families on the same clock (StillTrack) — frozen losslessly
  into the sibling format sprite-part/1, imported from recovered
  pose data by import-partrig, and compiled to dense frames only
  at render time. Use when a title's sprite animation is a
  part system with no skeleton (per-part TRS and cell swaps an
  FK pose vector cannot express), when importing SexPoseData-
  shaped pose documents, or when authoring new part-rig clips.
  Trigger keywords: PartRig, PartSheet, PartClip, StillTrack,
  sprite-part/1, import-partrig, UV cell, part rig, sparse
  keyframes.
metadata:
  category: game-2d
  domain: game-development
---

# PartRig — build sprite animation from named parts and sparse keys

PartRig is the second clip family in the project's sprite line.
The first family (OpenSprite line, `sprite-motion/1`) poses an FK
skeleton — Human19 / Animal23 — as dense per-frame pose vectors.
PartRig has **no skeleton at all**: a character is a table of
named parts, each part is a cell region of a sprite sheet, and
animation is a handful of sparse keyframes per part over a
normalised phase. The two families are orthogonal, not competing
(§5 gives the choice rule), and share one thing: the frozen-
document discipline of D-1397 — canonical form, a SHA-256 freeze
block, refusal by name, byte-identical twin runs.

**Content label:** `sfw` — this is a format and mechanism skill;
the mechanism is content-neutral and serves lumen (SFW) and
torogao (NSFW) alike. Per-title content determinations stay in
the title's own record.

## Provenance

Clean-room, from the Maji_Iki programme (user §3 CLEARED ruling
2026-12-18; build S0–S8 complete and merged to torogao `main`
2026-12-19, merge `460b27c9…`, conventions cure `ddc66293…`,
gates on the merged tree 144 passed / 0 failed on the PartRig
surface):

- Design of record: hatch
  `~/workspace/maji-iki-adaptation-20261218/DESIGN.md` — the
  PartRig surface, the two-models comparison, and the three
  frozen-compiler principles in §3 below.
- Landing of record: hatch
  `~/workspace/maji-iki-build-20261219/S1-RECORD.md` (PartRig +
  importer, gate PASS) and `RECORD.md` (programme ledger, S4
  runtime consumption, landing).
- Lineage: the OpenSprite adaptation (hatch
  `~/workspace/opensprite-adaptation-20261218/RECORD.md` +
  `SPEC-RE.md`) — PartRig is its L5 candidate, landed through
  the Maji_Iki build instead of as a standalone increment. The
  code lives in the sprite-motion workspace (core module
  `partrig` in `sprite-motion-core`, importer in
  `sprite-motion-cli`) and is consumed by torogao's PartRig
  runtime (S4).

The source system it was recovered from: Maji_Iki's homebrew
`SexPoseData` — ~56–60 named parts posed by phase / ease / TRS /
UV-cell keyframes. Unity's own 2D Animation / IK stack was
compiled into that title and **entirely unused**; do not census
a part-rig title through the engine's sprite-animation surface —
the pose data lives in the title's own data classes.

## 1. The model

### PartSheet

A texture plus a **uniform cell grid** — 64×64 px cells in
Maji_Iki (2048×2048 atlas, PPU 100); grid size and PPU are sheet
fields, never constants in code. The part table records, per
part: name, home cell region, pivot, and draw order. A part's
identity is the **(partId, label) pair** — the source lists some
ids twice, once as a Transform entry and once as a UV-cell entry
(`Breasts` / `Breasts_UV`), and both are real. F-prefixed flip
variants are **parts in their own right**, recorded with a
`flip_of` link — never a runtime flip flag, because the source
authors them as distinct cells. Whole-pose mirroring is the
opposite shape: `flipY` / `mirror_y` is a **freeze-time
derivation** producing a mirrored pose document (position.y and
Euler x/z negated; an exact involution), which freezes and
hashes like any other document.

Named gaps carried from the landing, not silently filled: per-
part texture identity is not in the pose data (the sheet names
its texture `unresolved-part-atlas` so the gap is greppable);
pivot is recorded as the transform origin `[0, 0]` milli, the
point the source's TRS poses about; draw order is the part-
table index, the only order the data carries.

### PartClip

A sparse keyframe clip: a set of **part tracks**, one per
animated part, each a list of keys ordered by phase. A key is
`{ phase, ease, easeBack, trs, uv_cell }`:

- `phase` — normalised 0–1 over the clip's clock (frozen as
  milli-phase).
- `trs` — the part's local position / Euler rotation / scale
  (frozen as milli-units, milliradians with Euler degrees
  wrapped, milli-percent).
- `uv_cell` — an integer cell coordinate, **or "unchanged"**:
  keys that move a part without swapping its cell, and keys
  that swap the cell without moving, are both normal.
- Tracks split by channel (`Trs` | `UvCell`) and by kind:
  **absolute** (the TRS is the part's local TRS) or **additive**
  (it composes onto the result of the tracks beneath it).

Composition (`compose_frame`), in start order — base pose
first, then additive layers: position, Euler **and scale all
ADD; scale never multiplies**. Clip UV cells are stepped
**overrides**, not additions. (This is resolved evidence, Q5:
no code in the source reads an "additive" label — every
reaction track composes additively by construction.)

Event keys (type / param / phase / volume) are clip data and
freeze with the clip. The trigger→clip **reaction table** is a
separate runtime asset — canonical and hash-stamped, never
frozen into a clip.

### StillTrack

The numbered-still mechanism generalised: a clip whose frames
are an ordered list of sprite indices (a numbered family),
sequenced on the same phase clock as the part tracks, so a
still set and part tracks can share one clip timeline. It is
the part-system analogue of the pose family's stepped cel-id
channel, promoted to a first-class track. Timing is per-
sequence **data**: the FADV form encodes
`imageId|duration|…` with `|ONCE` / `|LOOP:#n` tails (sibling-
parser default 20 ticks; advance is tick-count only); non-FADV
families are static state swaps with no timing.

### Clocks and easing — both closed vocabularies

A frozen clip states its clock in the freeze block: **clock
kind + tick length + counter step + phase offset**, at a
nominal 30 Hz. The three clock kinds of record:

| Clock | Behaviour | Of record |
|---|---|---|
| female-loop | Loops per pose; per-part `loopLengthOverride > 1` wins | Serialized 1000 ticks in all 4 Maji_Iki poses; fallback 628 when unset |
| boy-loop | Loops, gameplay-modulated advance, −0.25 phase offset | Serialized 1000; fallback 1000 |
| one-shot | `u = frame / durationFrames`, removed at `u ≥ 1` | `durationFrames = 200` ticks ≈ 6.67 s at 30 Hz |

"Unset" is a rule, not a guess: a serialized loop length ≤ 1
means unset and the fallback governs (the rule is implemented
in `sprite-part/1`; on Maji_Iki data it does not trigger — see
the decode warning in §4).

Easing is data with a **closed vocabulary** (Q1, from
`SexPoseData.EvaluateEase`): if `easeBack > 0.001` (strict) the
curve is easeInOutBack with `s = 1.70158 · easeBack · 1.525`
and `ease` is ignored; otherwise the curve is
`Lerp(u, u²(3−2u), Clamp01(ease))` — 0 linear, 1 smoothstep,
between a blend. Parameters come from the segment's **FROM**
key; output is **unclamped** (Back overshoot extrapolates the
TRS — the battery proves −0.09968184 at u=0.25 / easeBack=1).
Never freeze an easing as an opaque float whose meaning lives
in someone else's runtime.

## 2. The frozen format — `sprite-part/1`

PartRig ships as a **sibling format**, not a variant inside
`sprite-motion/1` (Q8, decided at S1): PartRig documents store
sparse keys plus a clock model; the pose format stores dense
integer frame vectors. A variant would force every existing
consumer to branch on two disjoint bodies and re-version the
pose format for a change that is not about poses. The project
grain is named, versioned format strings with per-format
parsers, and `sprite-part/1` follows it.

Shared freeze discipline with `sprite-motion/1`: canonical
sorted keys; a freeze block whose SHA-256 covers the canonical
form **without** the block; **refusal by name, never a silent
clamp** (interpolable cell channel, phase outside [0, 1], ease
outside [0, 1], easeBack outside [0, 2], non-finite values,
negative or out-of-grid cells, unordered keys, unknown
`flip_of` target, non-divisible loop clock — each refuses with
its name and the import otherwise proceeds); the frozen form
**re-validated on read**, hash reproduced, tamper refused.

## 3. The three frozen-compiler principles

These are the design's teaching to the whole frozen compiler
(D-1397), stated in DESIGN §3 and now standing on a landed
format — they apply to the Human19 / Animal23 family as
documentation even where that family's pipeline differs:

1. **Store keys, compile frames.** Sparse authored keyframes
   are the ideal frozen input: the source data already *is* a
   spec, so freezing is lossless by construction (quantise the
   keys; the dense frame vector is a *compiled output*, never
   the stored form). This inverts the pose family's pipeline —
   which freezes dense frames sampled from upstream — in a
   healthy way.
2. **Discrete channels step; they never interpolate.** UV
   cells join the cel-id channel as the second stepped
   quantity in the line. The freeze validator refuses a
   PartClip whose cell channel is marked interpolable, exactly
   as it refuses off-grid cel ids.
3. **Loop period is an explicit freeze parameter.**
   Phase-normalised timing decouples the spec from frame rate,
   and the source may carry no period in data at all — so the
   frozen document states its clock (kind, tick length, rate)
   in the freeze block instead of pretending the source stated
   one. Two freezes with different stated periods are
   different documents with different hashes. That is the
   honest outcome.

## 4. The importer — `import-partrig`

```
sprite-motion import-partrig <joined-values.json> <out-dir>
```

Pipeline: fathom-decoded pose values (the `SexPoseData` route
is `expand_unity_monobehaviours`; Sprite-record geometry comes
through fathom's Sprite surface where pivots / rects are
needed) → PartSheet + PartClip documents → freeze. Rules:

- **Control set first.** The sparse 3-keyframe actions
  (`boyActions`: phases 0 / 0.5 / 1.0 across 20 parts) are the
  importer's control: an importer that reproduces them exactly
  and flags drifted fields is behaving correctly; one that
  ingests drift silently is not. Maji_Iki gate: **480/480 keys
  exact**.
- **Drift is a named refusal, never ingested.** Detectors are
  the source's own declared ranges (phase / ease ∈ [0, 1],
  easeBack ∈ [0, 2]), non-finite values, and grid bounds.
  Refused keys are dropped by name; the import otherwise
  succeeds.
- **Decode `@r4` / `@r8` envelope hex as the IEEE bit
  pattern**, never as little-endian bytes. The Maji_Iki
  extraction's summary script made the LE error and
  manufactured a phantom drift census (a NaN, a phase
  ≈1.38e27, "loop lengths serialize 0.0") that a full rescan
  under the proven decode refuted — **0 of 1,588 imported keys
  violate any detector**, and loop lengths serialize 1000.0 in
  all four poses. Verify the decode convention against a
  field whose code initializer is known before trusting any
  float census (controls of record: `410b3333` = 8.7f,
  `447a0000` = 1000.0f).

Landing numbers (S1 gate, PASS): 4 poses → **28 clips, 1,588 /
1,588 keys kept, 0 refusals** on real data (the refusal path is
battery-proven on synthetic drift); twin-run byte identity
**9/9 files**; 21 new `partrig` battery tests; workspace
116 / 0. S4 then consumed the frozen documents in the torogao
runtime: 4/4 poses, 28/28 clip instances (12 one-shot)
exercised in the scripted playthrough.

## 5. When to reach for PartRig — and when not

| Question | PartRig (`sprite-part/1`) | Human19 / Animal23 (`sprite-motion/1`) |
|---|---|---|
| Rig | No skeleton; named parts on a sheet | FK skeleton, 19 human / 23 animal joints |
| Pose unit | Sparse keys per part track | Dense per-frame pose vector |
| Motion vocabulary | Per-part TRS, UV-cell swaps, still families | Joint angles, root displacement, stride / cel channels |
| Retargeting | None — a sheet's clips belong to that sheet's part table | Bind-offset retarget across characters on the rig |
| Freeze input | The authored keys themselves (lossless) | Frames sampled / tracked / authored upstream |

Reach for PartRig when the source — or the design — is a part
system: cell-swapping sprites, per-part TRS, numbered still
families, a title whose own data classes carry the poses.
Reach for the pose family when the motion is skeletal:
tracked or authored joint motion, retargeting across a cast,
FK evaluation. Joint-angle poses cannot express per-part TRS
or UV-cell swaps; part tracks cannot express FK retargeting.
Do not bend either model into the other — add the clip to the
family whose pose unit it already is.

Adjacent, not this skill: weighted-mesh puppets
(`game-2d-author-weighted-mesh-puppet`) and parameter/deformer puppets
(`game-authoring-author-cubism-inochi2d`) skin continuous meshes;
PartRig parts are rigid cell draws. Performance layering over
finished sprites is `game-2d-direct-sprite-acting`; route selection
across all media is `game-authoring-animate-a-character` — this skill
is the craft home its sprite route was missing for part-rig
work.

## 6. The Maji_Iki evidence — one pose system, no per-character sets

The load-bearing finding for future part-rig titles: the
source has **one shared pose system and no per-character
animation data at all**. Four pose documents (one per pose /
day variant) share the same clip set — a female-loop base, a
boy-loop base plus standing variants, and one-shot reaction
clips — over part tables of 56–60 parts; characters are
differentiated **at runtime**, not in the sprite data.
Consequences, by design:

- The PartSheet's part table is character-agnostic, and the
  format carries **no character concept**. Binding a character
  to a sheet is build-side design (in the Maji_Iki build, S4:
  identity / face / costume from the title's profile rows,
  still family by its name rule, voice keyed by short name) —
  recognise that binding model as *new design*, never as
  recovered mechanism.
- A per-character animation set in an extraction census of a
  part-rig title is a smell: look for the shared pose system
  and the runtime differentiation before multiplying clips.
- Mirrored pose variants are separate frozen documents
  sharing one sheet (the `flipY` derivation, §1), exactly the
  source's shape — one `SexPoseData` instance per variant.

## 7. Authoring procedure

1. **Census the part system first**: part table (names, cells,
   pivots, draw order), clip inventory with clock kinds, still
   families, reaction bindings. Name gaps (texture identity,
   pivots) in the record instead of filling them.
2. **Build the PartSheet** from the census; flip variants as
   parts with `flip_of`; grid and PPU as fields.
3. **Author or import the PartClips**: sparse keys only;
   absolute base tracks first, additive layers in composition
   order; UV keys stepped; easing from the closed vocabulary.
4. **Freeze** into `sprite-part/1` with the clock stated in
   the freeze block. Any refusal is cured at the source data
   or named in the record — never clamped away.
5. **Gate**: twin-run byte identity of every frozen document;
   the control set (where an import) reproduced exactly;
   re-parse and re-document byte-identically; then the
   runtime playthrough exercises every clip instance before
   the work is called landed.

## Boundary: OpenSprite sprite-motion ≠ PartRig

Two sprite families exist in the project and must not be
conflated. PartRig (`sprite-part/1`, skill
`game-2d-build-partrig`) is the Maji_Iki-derived part-rig
family: named parts on 64×64 UV-cell grids, sparse keyed
clips. The OpenSprite adaptation (selimagirel/OpenSprite,
MIT; census ADAPT 31 / REFERENCE 6 / REJECT 6) is a separate
clean-room Rust family — `sprite-motion-core` with Human19 /
Animal23 rigs, frozen-spec clips, guide stabilisation and a
command-stack editor — of record in
`opensprite-adaptation-20261218/RECORD.md`. Its AI model
weights are licence-BLOCKED and are never intake. Route a
task by which family's spec the artefact carries; neither
family's clips are valid input to the other's compiler.

## Failure classes

- FC-1 **Bent model** — forcing part data into pose vectors
  (or skeletal data into part tracks) instead of adding the
  clip to its own family (§5).
- FC-2 **Interpolated discrete channel** — a UV cell blended
  between cells; the freeze refuses it by name (§3.2).
- FC-3 **Silent drift ingestion** — out-of-range or non-finite
  keys frozen without a named refusal (§4).
- FC-4 **Phantom drift from a broken decode** — a float census
  trusted before its decode convention is control-proven (§4).
- FC-5 **Invented period** — a loop length asserted from data
  that does not carry one, instead of stated as a freeze
  parameter (§3.3).
- FC-6 **Per-character clip multiplication** — duplicating a
  shared pose system per character the source differentiates
  at runtime (§6).
