---
name: game-2d-operate-sprite-motion
description: >-
  Operate the estate's sprite-motion family — the clean-room Rust build of the
  OpenSprite motion system: Human19 / Animal23 FK rigs posed as dense
  per-frame pose vectors, frozen losslessly into sprite-motion/1, in the
  sprite-motion core/intake/cli/mcp crates and host adapters. Covers the
  intake contract (live-capture discipline, file-video timing constants),
  motion-guide validation, the freeze/thaw/register workflow, the
  independent-reference differential check, and the meister registration
  spine. Use when tracking, freezing, sampling, guide-checking, exporting or
  registering clips, wiring sprite-motion into lumen or torogao, or when a
  task names OpenSprite, Human19, Animal23 or sprite-motion/1. Trigger
  keywords: sprite-motion, OpenSprite, sprite-motion/1, Human19, Animal23,
  freeze-spec, thaw-spec, dump-preset, register, optical flow intake. Not
  PartRig: named parts on a UV-cell sheet with sparse keys are
  game-2d-build-partrig (sprite-part/1); the clip families are not
  interchangeable.
compatibility: >
  Requires the estate sprite-motion workspace on primo (fleet home ~/.GH/Qompass/sprite-motion; core/intake/cli/mcp crates, Rust edition 2024) and its `sprite-motion` CLI binary; host adapters build in each engine's own tree, never across the separation line.
metadata:
  domain: art-and-media
  category: game-2d
---

# Sprite-motion — operate the OpenSprite family

The sprite-motion family is the estate's clean-room Rust
build of the OpenSprite motion system (upstream
selimagirel/OpenSprite, MIT, pinned `cd86f71a…`, package
`opensprite@1.5.2`): a character is an FK skeleton —
**Human19** (19 joints) or **Animal23** — posed by dense
per-frame pose vectors (21–24 channels), sampled fractionally
with Fritsch–Butland Hermite interpolation, and frozen into
the canonical format **`sprite-motion/1`** under the frozen-
spec discipline of D-1397: canonical form, a SHA-256 freeze
block, refusal by name, byte-identical twin runs. This skill
is the operating procedure for that family; before it, the
procedures lived only in the programme records (gap register
G-08, hatch `~/workspace/re-gap-audit-20261220/REGISTER.md`).

**Content label:** `sfw` — this is a format and mechanism
skill; the mechanism is content-neutral. The shared core
lives in the Qompass (SFW) mirror, the lumen adapter admits
SFW-labelled assets only, and the torogao adapter lives in
torogao's own tree under the engine separation doctrine and
admits NSFW-labelled assets only (§5). The family serves
both engines; per-title content determinations stay in the
title's own record. This matches the sibling PartRig skill's
labelling for the same reason.

## Provenance and homes

- RE of record: hatch
  `~/workspace/full-re-animation-20261219/OPENSPRITE-RE.md`
  (RE-2 — every constant in §§2–3 below verified against the
  upstream source there) and
  `~/workspace/opensprite-adaptation-20261218/` (SPEC-RE,
  SPEC-EXPORT, census ADAPT 31 / REFERENCE 6 / REJECT 6).
- Build of record: hatch
  `~/workspace/full-re-animation-20261219/BUILD-OPENSPRITE.md`
  (Leg 4, 2026-12-19); closure census of record:
  `~/workspace/full-re-animation-20261219/OPENSPRITE-CLOSURE.md`
  incl. Addendum A.
- Fleet home: primo mirror `~/.GH/Qompass/sprite-motion`
  (machine: primo), workspace version 0.1.0, edition 2024,
  dependency-free, `clippy::all` deny. Crates:

| Crate | Role |
|---|---|
| `sprite-motion-core` | The mechanism: pose/clip model, FK `solve`, `between`/`cycle`/`frame`/`mix`, dynamics/contact, guides, edit command stack, rig/skin/raster, animals, export, freeze (`sprite-motion/1`), `registration`, and the `partrig` module (the sibling family's core — §6) |
| `sprite-motion-intake` | Intake-only mechanism: classical optical flow (`flow` — pyramid / match / warp / fusion / snap). Produces **candidates only**; no detector or learned model is loaded anywhere in it |
| `sprite-motion-cli` | The `sprite-motion` binary — the hand-usable surface (§4) |
| `sprite-motion-mcp` | The MCP surface: ten `sprite_motion_*` tools (`presets`, `rig_inspect`, `rig_animal`, `clip_freeze`, `clip_thaw`, `guide_check`, `clip_reanchor`, `guide_apply`, `track`, `export_pack`) |
| `lumen-sprite-motion` | The SFW host adapter (§5) |

Dual usability is the acceptance shape: every operation is
reachable surgically through code (core API / MCP tools) and
by hand (CLI verbs). A capability that exists only in code
is incomplete — that was the L4 remainder finding of record.

## 1. The model in one paragraph

A clip is a dense frame vector sequence at a stated fps over
21–24 channels: root/channels 0–1 in fractions of character
height, joint channels in degrees, channel 20 the cycle
phase, channel 23 (when present) the **stepped cel id** —
the only channel that never interpolates (`mix` steps it;
every other channel Hermite-samples). Sampling is
Fritsch–**Butland** (harmonic-mean tangents — not
Fritsch–Carlson; the correction is of record in RE-2 §1.2):
`between` for open/loop windows, `cycle` for cyclic clips,
`frame` for the loop blend, `mix` for linear resampling.
Playback smoothness is a *sampling* property (fractional
`between` under the tween gate), never a property of the
stored keys — export always writes whole frames.

## 2. The intake contract

Intake produces candidate clips only. Nothing intake emits
is a frozen spec until §4 runs. Two intake routes exist,
with constants verified in RE-2 §3 (full table in
`references/intake-contract.md`):

**Live capture discipline.** Capture settings persist as
exactly seven fields in `spriterig.capture.v1` (`smooth,
confidence, weight, plant, tween, fps, quality`; fps default
30 from the set {6,8,10,12,15,20,24,25,30,48,60}; quality
`Fast` / `Detailed`). The camera contract: ideal 960×540 @
30 fps; detection driven by `requestVideoFrameCallback`,
**single in-flight frame**; downscale long edge ≤640 (Fast)
/ ≤960 (other); results older than **400 ms are discarded**;
worker unresponsive **2500 ms** → local-model fallback;
local path throttled to one detection per **38 ms**.
Calibration is **not persisted** — it lives in the solver
only; do not design a workflow that expects to reload it.

**File-video extraction timing.** Range `[fromSec, toSec]`
at a capture fps from the same set; frame count
`n = max(1, ceil((end−start)·fps − 1e-6))`; **refused
unless range ≤120 s and n ≤ 3600**; frame `i` is sought at
`start + i/fps`. Tracking proceeds outward from the
confirmed reference frame in both directions (detection
fused with optical-flow propagation); re-filtering is
chronological through a fresh solver calibrated on the
reference sample, with the solver floor set to the element
at index `floor(0.94·count)` of the sorted confident ankle
heights (an index into the sorted array, not a percentile
interpolation). Manual corrections spread over radius
`clamp(round(fps·0.18), 2, 8)` frames with smoothstep
falloff, recomputed from the raw samples each time.

**Optical flow** (`sprite-motion-intake::flow`) is the
fallback and filler, never a pose source: grayscale
`(3R+4G+B)/8`; pyramid ≤512 px long edge, 2×2 box halving,
≤4 levels, stop <23 px; template radius 7 at level 0 else
5, span ±5 coarsest / ±2 finer, SAD + `2·(dx²+dy²)` prior,
score `clamp(1 − best/((2r+1)²·58), 0, 0.99)`, contrast <6
skips the level; `warp_points` carries parent-delta priors,
falls back below 0.42 (score cap 0.52), and clamps bind
lengths to [0.68, 1.25]×; fusion gate 0.35, weight
`clamp((score−threshold)·2.6, 0.45, 1)`; gradient snapping
threshold 38, radius `clamp(floor(tol·h·0.65), 2, 22)`.
Flow points re-enter through the solver; flow never writes
pose channels directly.

**Licence boundary at intake:** the upstream AI weights
(Pose Landmarker lite/full, U²-NetP ONNX) are licence-
**BLOCKED** — never download, carry, or load them. The
detector is an interface with a 33-landmark output
contract; the segmentation stage is adapted
model-agnostically. Starter art, cel atlases, stage images
and named media are likewise BLOCKED and are not intake.

## 3. Motion-guide validation

A motion guide is a `curves-1` document a tracked
performance is soft-clamped toward. Validation is total and
runs **before** any application — `sprite-motion
guide-check <guide.json>` (core `parse_guide`; MCP
`sprite_motion_guide_check`). The rules (RE-2 §4; full
table in `references/motion-guide-validation.md`):

- Format tag ∈ {`OpenSprite/curves-1`,
  `SpriteRig/curves-1`}; anything else, an unparseable
  document, or an empty channel set refuses with
  `Choose an OpenSprite motion guide.`
- Channel ids match `/^([0-9]|1[0-9]|21)$/` — channels
  0–19 and 21 only. **Channel 20 (cycle phase) is never
  guidable**; 22–24 likewise refuse. Every other violation
  refuses with `Invalid motion guide keyframes.` — those
  two strings are the only error texts.
- Per channel: keys non-empty, each exactly
  `[finite, finite]`, time ∈ [0, 86400] and **strictly
  increasing**, |value| ≤ 1 for channels 0–1 else ≤ 1080;
  allowance finite ∈ [0, 180] (0 = hard pin). Guide files
  are size-capped at 2 MB at load.
- Evaluation: `curve_value` clamps outside the key range to
  the end values, endpoint tangents 0; `guided()` applies
  `center + limit·tanh(error/limit)` (allowance as limit);
  ground mode re-derives channel 1 from FK. Evaluate by
  hand with `sprite-motion guide-eval <guide.json>
  --channel <id> --t <seconds>`; apply with `guide-apply`.

A guide that fails validation is refused whole — never
partially applied, never repaired by clamping its keys
into range.

## 4. Freeze / thaw / register — the workflow

The landed path, in order (verb surface from the CLI's own
usage text, read from the crate 2026-12-20; detail in
`references/freeze-thaw-register.md`):

1. **Obtain a candidate clip** — from intake (§2), from a
   preset (`dump-preset <name>`, `presets [--animals]`),
   from tracking (`track <art.png> <landmarks.json>`), or
   authored as a clips JSON (one clip object or an array;
   on input `start`/`end`/`blend` may be omitted and
   default to the full range with no blend).
2. **Freeze**: `freeze-spec <clips.json> [-o <out.json>]`
   writes the strict `sprite-motion/1` document — canonical
   form plus the SHA-256 freeze block over the canonical
   form without the block. Freeze refuses by name (never
   silently clamps); a refusal is cured at the source data
   or named in the record. (`freeze` / `thaw` are the
   older clip-level pair; `freeze-spec` / `thaw-spec` are
   the spec-level pair of record.)
3. **Thaw and re-validate**: `thaw-spec <frozen-spec.json>`
   re-parses and re-validates the frozen form and
   reproduces its hash; a tampered document refuses. The
   host adapters enforce the same round trip (§5).
4. **Sample to prove it**: `sample (<clips.json> |
   --preset <name>) --frame <i> --progress <f> [--no-loop]`
   exercises fractional sampling, including at the loop
   seam (last frame, progress 0.5 — the wrap path).
5. **Differential-check** the sampled output (§7) before
   the clip is called landed.
6. **Register**: `register <frozen-spec.json> --character
   <id> --rig-hash <hex> --label sfw|nsfw [--art-hash
   <hex>]... [--provenance <text>] [--meister-bin <path>
   --project <id> [--store-root <path>] [--record-id
   <id>]]` emits (and, with the meister options, files) a
   meister manifest entry of kind `sprite-motion`:
   character id, rig hash, art hashes, frozen-clip hashes,
   content label, provenance. Registration refuses by
   name: non-SHA-256-hex or uppercase hashes, empty
   character id, wrong kind, and an entry registering no
   art and no clips. The label decides the registry home
   (§5) — a cross-label registration refuses
   `lane_mismatch`.

Export, when a sheet is the deliverable: `export <art.png>
<clips.json> <out-dir>` (deterministic sheet + atlas;
`--expect-hash <hex>` pins the frozen clip set and refuses
on mismatch).

## 5. Host adapters and the separation doctrine

- **lumen (SFW)**: `lumen-sprite-motion` in the shared
  workspace, plus lumen's own in-tree fold
  (`crates/sprite-motion-core` + `crates/lumen-sprite-motion`
  in lumen's tree, byte-identical core sources).
  `freeze_and_admit` freezes then admits; `admit`
  re-validates a frozen clip by round-tripping its
  canonical document before recording it, and refuses a
  duplicate spec hash. NSFW-labelled registrations are
  refused here by name (`check_label_for_lumen`).
- **torogao (NSFW)**: the adapter and its core live in
  torogao's own tree (primo `~/.GH/NTRanch/torogao`,
  `crates/torogao-sprite-motion` +
  `crates/torogao-sprite-motion-core`) — the shared
  workspace's torogao adapter was **removed 2026-12-19**
  under the engine separation doctrine: each engine
  carries its own in-tree implementation in its own org's
  tree, no cross-org shared-core dependency. The mirror
  image refusal holds: an SFW label arriving at the
  torogao side refuses.
- **meister** registers and stores; it never evaluates.
  The registry-store integration is landed (core
  `registration` + CLI `register` + meister's `sprites`
  record family, `meister_sprite_register` /
  `meister_sprite_get`), and the rebuild-from-manifest
  proof is of record (frozen clips rebuild byte-exact;
  tampered or missing pool artefacts refuse by hash).
- **ardor** carries its own in-tree core copy plus four
  panel tools (`sprite_preset_dump`, `sprite_clip_sample`,
  `sprite_guide_eval`, `sprite_clip_inspect`) and the
  ardor-tui sprite-motion workflow group — the hand-usable
  editor surface over the command stack.

## 6. Boundary: sprite-motion ≠ PartRig

Two sprite families exist in the estate and must not be
conflated. This family (OpenSprite line, `sprite-motion/1`)
poses an FK skeleton — Human19 / Animal23 — as dense
per-frame pose vectors, with bind-offset retargeting across
characters on the rig. PartRig (`sprite-part/1`, skill
`game-2d-build-partrig`) is the Maji_Iki-derived part-rig
family: **no skeleton at all** — named parts on a uniform
UV-cell sheet, posed by sparse phase keyframes carrying
ease, local TRS and integer UV cells, with numbered still
families on the same clock. Joint-angle poses cannot
express per-part TRS or UV-cell swaps; part tracks cannot
express FK retargeting. Route a task by which family's spec
the artefact carries; neither family's clips are valid
input to the other's compiler. (The core crate hosts the
`partrig` module and the CLI hosts `import-partrig` as a
matter of workspace placement — that does not merge the
families or their formats.)

Choice rule, short form: skeletal motion, tracked or
authored joint motion, retargeting across a cast → this
skill. A part system — cell-swapping sprites, per-part TRS,
numbered stills, a title whose own data classes carry the
poses → `game-2d-build-partrig`.

## 7. The differential check — the proof step

A landed implementation is not trusted on its own battery
alone. The programme's strongest cheap proof, and the
required final step before a clip or fold is called
landed: sample the implementation **through its real CLI**
and compare value-by-value against an **independent
implementation of only the verified formulas** (RE-2
§§1–2), reporting agreement as max |diff| over N values.
Numbers of record (2026-12-19, primo, Leg 4 §10 discharge):
the upstream-authored Run preset clip sampled at 7 progress
points × every frame — **2,254 channel values, max |diff|
= 0.0**; the recorded guide `Ruby.guide.json` evaluated at
41 points per channel — **779 points, max |diff| = 5.7e-14**
(JSON decimal printing precision). The same check through
lumen's own folded copy and through the live ardor panel
also MATCHED. Procedure and reporting shape:
`references/differential-check.md`. The pattern's estate
home is the game-pipeline skill's verification discipline
(`ai-mcp-mcp-skill-over-mcp-async-run-fathom-game-pipeline`);
this skill cites the pattern and applies it to
sprite-motion — it does not fork the pipeline skill's
procedure.

## 8. Known-open residuals — named, not dropped

From OPENSPRITE-CLOSURE Addendum A §A.2, still open at
this skill's authoring (2026-12-20):

1. **L8 keeper stress test — NOT RUN.** No in-engine
   (lumen/torogao) playback of the folded build and no
   Owner eye verdict on it exists. §10's tool-form
   discharge (§7) expressly did not cover this; it is a
   separate, Owner-present gate. This skill's procedures
   attach there: when the stress test is commissioned,
   it runs the §4 workflow end-to-end inside the engine
   host and records its evidence against this residual.
2. **Lumen host wiring — follow-on.** Lumen's live
   workflows do not yet call the folded crates; the fold
   landed the crates as workspace members, not the host
   wiring (register entry G-38). Until it lands, the
   lumen-side path of record is the adapter API + CLI,
   not a lumen workflow entry point.
3. **Meister golden-manifest fixture — specified, not
   implemented** (G-38): a shared fixture checked into
   both the sprite-motion and meister repos so a
   `Registration::to_value` field drift fails at commit
   time, not at rebuild time.
4. **Unpushed folds**: the lumen fold branch and the
   ardor panel branch stood unpushed/unmerged at the
   Addendum A verification, awaiting the Owner's per-push
   word. Verify live branch state before quoting it.
5. **Video-studio interactive surface (R-2)** stands as
   census REFERENCE by design — the extraction semantics
   are built (§2); no interactive seek/review/correction
   surface is commissioned. R-3 (detector internals) and
   R-4 (CSS/presentation) stand exempt by design.
6. **Seat removal**: the E-21 preflight has not been run
   over the OpenSprite original seat; this skill does not
   argue its removal.
7. Pedantic clippy warnings workspace-wide stand not
   zeroed (`clippy::all` is deny and clean — pedantic
   only).

## Failure classes

- FC-1 **Bent family** — forcing part-rig data into pose
  vectors (or skeletal data into part tracks) instead of
  routing the clip to its own family (§6).
- FC-2 **Blocked-weight intake** — downloading, carrying
  or loading the licence-BLOCKED AI weights or starter
  media as an intake shortcut (§2).
- FC-3 **Interpolated cel channel** — treating channel 23
  as continuous; it steps, in `mix` and everywhere (§1).
- FC-4 **Clamped guide** — repairing an invalid guide into
  range instead of taking the named refusal (§3).
- FC-5 **Self-graded landing** — calling a clip or fold
  landed on its own test battery without the §7
  differential check against an independent reference.
- FC-6 **Cross-label registration** — registering an asset
  under the other engine's label or registry home (§5);
  the adapters refuse it by name — do not route around
  the refusal.
- FC-7 **Residual laundering** — reporting the programme
  "complete" while §8's L8 stress test / eye verdict
  stands open, or quoting §10's tool-form discharge as
  covering it.

## Guardrails

- Preconditions: the clip's family is established (sprite-motion/1 FK rigs — never PartRig data), the intake contract for the source is satisfied, and the motion guide validates before any freeze.
- Forbidden: intaking the licence-BLOCKED AI weights or starter media; treating channel 23 as continuous (it steps); repairing an invalid guide into range instead of taking the named refusal; registering an asset under the other engine's label or registry home; calling a landing proven on its own test battery without the differential check.
- Stop conditions: a guide fails validation, or the differential check disagrees with the independent reference — the workflow stops at that step with the disagreement named.
- Owner-escalation acts: none by default; programme-completeness claims stand down while a named residual (the L8 stress test, an eye verdict) is open — residuals are reported, never laundered.

## Outputs

- Artefacts: frozen sprite-motion/1 clips (freeze), thawed working copies, registered clips on the meister spine, exported presets, and the differential-check result against the independent reference.
- Homes: clips land in the fleet home on primo (~/.GH/Qompass/sprite-motion) and register in the consuming engine's own tree (lumen or torogao, never across the separation line).
- Formats: dense per-frame pose vectors (21–24 channels) frozen losslessly in canonical form with the SHA-256 freeze block; channel 23 steps discretely.
- Verification: the differential check against an independent reference implementation, plus byte-identical twin freezes — a clip's own battery alone never carries a landing.
- Failure output: the failure class (FC-1 to FC-7) named with the clip and step — never a thawed or clamped repair presented as the frozen original.

