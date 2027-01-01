---
name: game-3d-rigify-blender
description: "Rig Blender characters in the Owner's Tiger Style. The production route is parametric: the D-654 builder (build_character.py) authors skeleton and weights by construction from a foundry spec, verified by the A10.1 rotation-from-rest battery and the A10.2 export census. Rigify is a named legacy/special-case route in this skill — meta-rig placement, the bone-roll gate, weight painting, IK/FK conventions — for characters the parametric route does not cover. Use when building or verifying a parametric fleet rig, running the A10 gates, diagnosing a weight-transfer failure, or rigging a special case with Rigify in Blender. Distilled in part from Noggi's beginner Rigify tutorial (YouTube KgAdfoa32IA), with the Blender manual as primary source where the two differ."
compatibility: Requires the official estate Blender build on primo at /opt/Blender/bin/blender (5.3.0) — the PATH/Arch build segfaults on IK-carrying files and is never used for rig work; GPU runs are pinned with the NVIDIA Vulkan ICD.
metadata:
  domain: art-and-media
---

<!-- SPLIT AT NEXT MATERIAL EDIT — this SKILL.md exceeds the Agent Skills 500-line recommendation (639 body lines at the 2026-12-12 census). At the next material edit, split the overflow into references/ rather than growing the body (Owner ruling 2026-12-12, conventions audit §11). -->

# Blender Character Rigging — parametric route primary, Rigify legacy

## Purpose

Produce character rigs that deform correctly, survive adversarial poses,
and export cleanly into the estate's hub format. Safety order, always:
**Safety > Performance > Developer Experience.** Two routes live in this
skill, in this order:

1. **The parametric route (production, primary).** The D-654 parametric
   builder (`build_character.py`) authors the skeleton, skin weights and
   morph panel from the character's foundry spec in one pass — the rig
   is carried by construction, there is no skeleton fit and no weight
   transfer, and the A10 gates (§Production verification surface) are the
   verification surface. This is how the fleet is built
   (`~/workspace/fleet-buildout-20261201/RIGS-BATCH1-RECORD.md`,
   `RIGS-BATCH2-RECORD.md`; ledger L-159).
2. **The Rigify route (legacy / special-case).** Place a meta-rig,
   generate the control rig, customize, weight-paint, gate — the full
   craft in §§1–8 below. It is retained for characters and jobs the
   parametric route does not cover (one-off control-rig authoring,
   non-spec characters, the Source annex's export discipline). It is
   **not** the production doctrine for fleet characters any more; do
   not start a fleet rig here.

Anything this file states about Blender behavior that matters to a
gate gets verified on primo's actual Blender before it is relied on (see
Determinism and version rules).

## Production verification surface — A10.1 battery and A10.2 census

For a parametric build there is nothing to fit or transfer; the gates
below are what prove the artefact. Both ran per girl in the fleet
batches, each with its positive control in the same session.

- **A10.1 bend battery (rotation-from-rest).** The battery instrument of
  record poses 5 joints (elbow, knee, hip, shoulder, spine) by
  rotation-from-rest and reads the articulation back, plus a weight-leak
  check. Fleet result of record: PASS 5/5 + leak PASS per girl
  (RIGS-BATCH1/2); on Alma's produced artefact, 5/5 with 0.0° read-back
  error each (`PRINCIPALS-RECORD.md` §2.5).
- **A10.2 export census.** Blend census (joints, per-mesh morphs,
  weight coverage — 0 zero-weight, 0 over-4 required) must agree with
  the GLB census. Planted controls are part of the gate: 50 planted
  zeroed verts detected exactly by the coverage census; a planted bone
  rename detected by name (census rc 2). **L-160 caveat:** a GLB
  zero-weight count alone never carries A10.2 — Blender's glTF exporter
  binds unskinned vertices to an added `neutral_bone` joint with real
  weight, so a planted-bad artefact reads 0 zero-weight on the GLB side
  while its skin grows (162 → 163 joints on Alma's plant). The census
  trips on the pair of signals — blend-side zero count and GLB
  joint-count agreement — never on GLB weight sums alone.

## Weight-transfer failure modes (ledger L-157, L-159, L-160)

These bind every lane that still transfers weights (Wrap/Data Transfer
fits of likeness meshes), and their *tells* run as census checks even on
parametric builds, where the failure modes themselves cannot occur.

- **L-157 (1) — Data Transfer writes NOTHING silently.** Blender's Data
  Transfer operator reports success while writing nothing when the
  target mesh lacks pre-created vertex groups (proven: 0/10,243 verts
  weighted; pre-creating the 54 groups first gave 10,243/10,243). Any
  transfer script must create the groups explicitly and verify coverage
  by count, never by the operator's return.
- **L-157 (2) — nearest-surface fails across rest-pose divergence.**
  Where the two bodies' rest poses diverge, nearest-surface
  correspondence maps verts onto the wrong body region (palm/forearm
  verts took thigh weights; hand+finger mass exactly 0.0 while coverage
  read "0 zero-weight verts" — full but wrong). The tell is per-joint
  weight-mass comparison against the source. **Cure: region-scoped
  transfer** — deterministic segment-proximity weights (inverse-square
  over the fitted chain, capsule region, smooth blend band at the
  boundary), plus re-transfer of any garment that inherited the broken
  region.
- **L-159 — a parametric build carries its rig by construction.** The
  builder authors skeleton + weights + panel from the spec in one pass;
  there is no transfer, so the L-157 modes cannot occur. Do not
  re-derive a transfer for a parametric build; run the gates as the
  verification surface, including the L-157 tells as census checks
  (0 zero-weight verts on every mesh; hand/finger mass present on all
  hand groups).
- **L-160 — the `neutral_bone` sink.** See the A10.2 caveat above:
  GLB zero-weight counts alone never carry the census verdict.

Primary sources, in order of authority:

- Estate terminology register
  (`~/workspace/engine-terminology-20261103/TERMINOLOGY.md`, D-655) —
  platform terms and crosswalks for everything this skill names.
- Blender manual, Rigify add-on documentation and its **Bone Placement
  Guide** — primary source wherever it and any tutorial differ.
- Noggi, "The Character Rigging Tutorial I Wish I Had As A Beginner"
  (YouTube `KgAdfoa32IA`) — the workflow skeleton and the practical
  disciplines (notably the bone-roll / axis-orientation section) that this
  skill turns into named gates. Techniques and structure only; this skill
  is an original synthesis, not a transcript.
- A Guilty Gear bone-placement guide circulates in the community and is
  referenced by the tutorial; treat it as a secondary cross-check on joint
  placement, never as authority over the Blender manual.

## Doctrine

0. **Parametric first for fleet characters.** A character with a foundry
   spec is built by the D-654 builder (§Purpose, route 1) and verified
   by the A10 surface — not rigged by hand in Blender. The doctrines
   below govern the Rigify legacy/special-case route and any manual
   rigging work.
1. **Meta-rig first, always (Rigify route).** On the Rigify route, never
   build a production rig bone-by-bone from scratch when a Rigify
   meta-rig fits the character. A hand-built rig re-solves problems
   Rigify already solved (limb systems, IK/FK switching, snapping,
   control shapes) and solves them worse. Start from
   the stock Human meta-rig (or the closest stock meta-rig), place it,
   generate, then customize the generated rig.
2. **The meta-rig is data, not sculpture.** Joint positions live in a
   recorded joint table (see Determinism), so a rig can be rebuilt from
   scratch by script and diffed. Clicking is for exploration; the
   deliverable rig is always the output of a rerunnable script.
3. **Gates before artistry.** A rig does not advance past a failed gate
   because it "looks fine in the viewport." The bone-roll gate (§4) and
   the weight census (§6) are pass/fail, with evidence.
4. **Blender is an instrument, not the truth.** The hub format
   (lumen / Torogao records) is the source of truth for a character. A
   `.blend` file is a derived, rebuildable artifact. Rig decisions that
   the hub cannot represent are escalated, not silently kept in Blender.

## Workflow — Rigify route (legacy / special-case)

The legacy/special-case Rigify workflow (meta-rig setup through Generate, in tutorial chapter order) lives in `references/rigify-legacy-workflow.md` — moved there 2026-12-24 to keep this file under the spec’s 500-line guide; load it when a character actually takes the Rigify route. Fleet characters do not enter this workflow (see Doctrine).

The annex names the `rigify_type` values for each meta-rig part; the pointer summary here keeps the workflow’s stage order in the section above.

## Retopology bench (named configuration)

Retopology is not a session habit; it is a declared bench. A shell
built over a sculpt runs under a recorded bench configuration, and
the output carries the record that produced it, so the result can
be re-run or audited. The estate record is `lumen.retopo-bench` v1
(loader/validator in lumen-factory's `retopo` module; the checked-in
face bench is `assets/retopo-bench-face.v1.json` in that crate, and
the bench run is its `blender/retopo_bench.py`).

**Configuration fields (all recorded, none improvised in-session):**

- **Projection target** — the sculpt object the shell projects
  onto, named once; the Shrinkwrap modifier's target is that name.
- **Snap mode** — face snapping on a face bench. Snap is toggled
  off only while repositioning duplicates, never as the bench.
- **Modifier stack, in order** — Mirror (axis, clipping on, merge
  distance recorded) → Subdivision (Simple on a face bench; levels
  recorded) → Shrinkwrap (nearest-surfacepoint; offset recorded).
  Any other order is not this bench.
- **Relax pass** — iterations and blend factor recorded; the pass
  is a slide-relax over the shell that skips exclusion-zone
  vertices entirely.

**Exclusion-zone discipline.** Fragile zones are named
vertex-region definitions in the record, not areas the operator
remembers to avoid: nose and mouth on the face, the armpit on the
body, and mesh boundaries (vertices on boundary edges) everywhere.
A box zone carries its selection box in sculpt space; the boundary
zone selects boundary-edge vertices. A face bench with an empty
exclusion list is invalid — the loader refuses it — and a zone
naming a region the fixture in front of you does not have is a
typed refusal, not a silent no-op zone.

**The bench gates (pass/fail, quantified):**

- **Re-run gate:** the same sculpt retopologised under the
  recorded bench reproduces the shell's census on a re-run —
  vertex/face counts, boundary parity at the joins (the two parts'
  seam loops carry equal vertex counts before welding), and the
  shell geometry hash. Byte-identical export beats census-identical;
  claim only what the run measured.
- **Damage gate:** the same fixture run with the exclusion zones
  removed must show the documented damage, quantified — the
  nose/mouth-zone vertices' displacement and their distance from
  the sculpt surface, in metres, against the bench run's zero (or
  near-zero) values. "The nose looked worse" is not the gate.
- The census sidecar written beside the shell embeds the full
  bench record and its SHA-256; a shell without its sidecar is an
  unaudited shell.

## Estate wiring

- **Hub first.** A rig built here is an intermediate. The character's
  canonical definition — bone hierarchy, proportions, control scope, style
  decisions (stretch, IK defaults, influence budget) — lives in the hub
  records (lumen / Torogao). Export/conversion to the hub runs through
  the pipeline's named converters; a rig feature with no hub
  representation is escalated before it is built on.
- **The Blender connector today** (`custom.blender`,
  `~/workspace/custom-connectors/custom.blender/CONNECTOR.md`) provides
  exactly: `version` probe, `glb-census`, `blend-census` (objects,
  armature bone counts, shape keys, actions, materials, images), and
  `render-frame`. It **reads and renders; it does not edit, save, or
  convert.** Those are this skill's honest verification limits: census
  and render evidence come from the connector; rig *construction* runs
  as task-local bpy scripts on primo under the connector's rules
  (stock Blender Python API, script auto-execution kept off for
  untrusted files, primo paths absolute), and a task script graduates
  into the connector only after it proves out repeatedly — the
  connector's own rule.
- **GPU pinning.** Any Blender invocation that touches the GPU on primo
  (rendering included) runs with
  `VK_ICD_FILENAMES=/usr/share/vulkan/icd.d/nvidia_icd.json` in the
  environment, so Vulkan enumerates only the NVIDIA device and never
  the Intel iGPU.
- **Candidate connector tools (FUTURE — these do not exist yet).** This
  skill's gates imply three tools worth graduating into the Blender
  connector once their task-local scripts have proven out:
  `validate_rig_axes` (the §4 roll audit as a headless check),
  `census_weight_coverage` (the §6 census as a headless check), and
  `apply_metarig` (scripted meta-rig placement from a joint table +
  Generate). Until they exist, do not cite them as available; run the
  underlying task-local scripts and say so.

## Source-target annex — Blender ⇄ Source (BST, flexes) — added 2026-11-30

When the export target is Source (an SFM-ready MDL set), the rig
and its face work obey a second discipline on top of the Rigify
route above. Codified from the PteJack/SFM study programme
(`~/workspace/ptejack-sfm-tutorials-20261129/`, extractions
A-2/A-13/A-36/A-39; Bloch: SFW mechanism, provenance tagged per
item). Terminology is the register's Source crosswalk
(`~/workspace/engine-terminology-20261103/TERMINOLOGY.md`): in
Source sentences the per-vertex deformation is a **flex**,
authored here as a shape key, and estate-neutral text calls it a
morph target.

**Interchange.** Blender Source Tools (BST, the BleST lineage)
exports SMD/DMX + VTA; studiomdl compiles the QC into the MDL
set. Import of foreign models into Blender for this route is
A-2's census (FBX, XNA Lara, MMD, MDL/SMD/DMX, OBJ, DAE, PSK —
per-format settings are config, recorded in the extraction, not
re-derived per job).

**Flex authoring discipline (A-13, A-36 §§37–47).**

- **Basis before everything.** Apply all mesh-manipulating
  modifiers (Mirror included) *before* the Basis key exists —
  after keys exist they error; the Armature modifier is exempt.
  Pose discipline first: armature in Pose Mode → Clear
  Transforms (All), so Basis captures the model's natural rest.
- **Decide bone vs flex by motion shape:** rotation → bone;
  short straight-line travel → flex/shape key.
- **Underscore is a demotion.** A `_` in a key name makes it a
  corrective (no flex control of its own). Estate face channels
  destined for Source export carry no underscores.
- **Object topology is decided before keys.** SMD/VTA export
  produces one VTA per model — flexes split across objects may
  drop at compile; same-named keys on joined objects merge into
  one key moving both parts. DMX export lifts the one-object
  rule (no duplicated shape names across objects; **≤128 flexes
  per DMX-compiled model**; rename unique or join down to fit).
- **Authoring loop per key:** Object Mode → select key → Edit
  Mode at value 1 with "apply shape in edit mode" → model
  (proportional editing, Connected; pivot choice — Individual
  Origins vs Median Point — is a deformation decision) → test
  at intermediate slider values → clear all active shapes
  before starting the next key, or keys contaminate each other.
- **Combinations are baked, not assumed:** New Shape from Mix
  bakes the current combination into a new key (blink/wink
  class). Keys are additive; over-blending distorts (watch
  teeth). The negative-flip procedure (Min −1 → slider −1 →
  New Shape from Mix → restore) captures a shape's negative.
- **Mirroring is evidence, not a promise:** Mirror Shape Key
  (fallback: Mirror by Topology) reports the mirrored vertex
  count — partial transfers are judged by playing them; a
  tri-mesh worked example failed 259/2,772 vertices and was
  unusable. Quad meshes mirror materially better.
- **Stereo/split controls are a controller-file act**
  (Advanced route, per object): BleST generates the DMX
  controller text; stereo conversion flips the `stereo` bool;
  **DMX Stereo Balance is set once per object — sharpness
  97–98.5% in the author's practice (default 90%)**, centre by
  axis or weight-painted vertex group for asymmetric models.
  Name flexes as Valve does so they land in SFM's predefined
  control groups (cross-ref: the animate-a-character SFM annex
  and A-39's declaration file).
- **Eyes are a QC act, not a texture act** (A-36 §§38–41, C3
  programme): Valve eyes = dynamic irises over a texture, one
  uniquely named material per eyeball, coordinates measured
  from the mesh (3D cursor at each eye's centre) into QC_Eyes
  output; `$body` becomes `$model` to carry `eyeball` +
  flexcontroller declarations.

**Armature/weight discipline for studiomdl (A-36).** Bone and
flex names are authoring acts with a downstream surface: SFM
groups controls by exact name against
`sfm_defaultanimationgroups.txt` — name bones/flexes to the
file's conventions (HWM reference names in A-35) or declare the
new names (A-39), or the controls land in Unknown and are
effectively un-animatable. Weight work follows §6 of this skill
unchanged; the Source-specific failure is a *naming* failure,
not a weights failure.

**Honest state.** This annex codifies studied technique. The
flex round-trip replication (programme PLAN test 3 — author a
flex here, export via BST, verify it moves in SFM with its
mechanism named, hero-review rule 10) is **NOT RUN**: it is
gated on the Owner's Steam corpus (SFM install) and the
Crowbar programme's §9.4 entry criteria. Until that gate runs,
flex work shipped through this annex is proven at the Blender
side only, and the brief must say so.

## Determinism and version rules

- **Scripted over manual, wherever the step allows.** Meta-rig
  creation, joint placement (from the joint table), symmetrize,
  Generate, snapping setup, property defaults, bind, census, gate
  poses, and renders are bpy script steps. Manual work is exploratory
  only; anything discovered manually is transcribed into the script and
  the rig is rebuilt from it before the gate run.
- **The joint table is a file.** Meta-rig joint positions (bone name →
  head/tail coordinates, plus roll values after §4) live in a versioned
  data file in the task directory (JSON or the project's data format),
  never only inside a `.blend`. Rebuilding from the table on a clean
  file must reproduce the rig; a rebuild that differs is a determinism
  failure and stops the line.
- **Version expectations are verified, never invented.** Current lanes
  run the **official Blender 5.3.0** build (the fleet rig batches and
  panel-completion cure ran on it throughout) — the older "5.2.3 LTS"
  expectation in this skill is superseded, corrected 2026-12-01. Still
  run the connector `version` probe at the start of any rigging session
  and record the actual version in the task report. Rigify behavior
  (meta-rig bone sets, property names, operator names) is
  version-sensitive; when the probed version differs from 5.3.0,
  re-verify the operator names in this skill against that Blender
  before running them, and record the discrepancy.
- **Two-build trap.** Primo carries two Blender builds: the PATH/Arch
  build and the pinned official build. The Arch build segfaults during
  depsgraph evaluation of any active IK pose-bone constraint, so any
  IK-carrying file dies on a plain headless open under it and opens
  cleanly under the official build. Rule: use the OFFICIAL build for
  anything with IK (and for rigging-class work generally); never unmute
  IK constraints while on the Arch build.
- **Bounded, headless runs.** Rig build scripts run headless with an
  explicit timeout and captured output; a non-zero exit or a Python
  traceback fails the run even if a `.blend` was written.

## Review checklist

- [ ] Route named: parametric (fleet/spec characters) or Rigify
      legacy/special-case, with the reason if Rigify was chosen for a
      character the parametric route covers.
- [ ] Parametric route: build from the hash-verified foundry spec;
      A10.2 census PASS with both planted controls TRIPPED (zero-weight
      plant detected blend-side; GLB joint count agrees — L-160);
      A10.1 battery PASS 5/5 rotation-from-rest + weight leak PASS;
      L-157 tells run as census checks (0 zero-weight verts, hand/finger
      mass present).
- [ ] Any weight transfer: vertex groups pre-created before Data
      Transfer and coverage verified by count (L-157.1); per-joint mass
      compared against the source (L-157.2); region-scoped cure applied
      where rest poses diverge.
- [ ] Rigify enabled by script; Blender version probed on primo and
      recorded (official 5.3.0 expected; official build used for any
      IK-carrying file).
- [ ] Meta-rig first (Rigify route): stock meta-rig used; no hand-built production rig.
- [ ] Placement check passed in full (joints on pivots, inside mesh,
      natural pre-bend, heel at ground contact, one side symmetrized,
      `.L`/`.R` suffixes exact).
- [ ] **Bone-roll gate passed:** axes read in Edit Mode with Viewport
      Display axes on; local-rotation probe (`R` + axis twice) clean on
      every limb chain; failures fixed at the meta-rig and re-probed;
      audit recorded.
- [ ] Generate ran clean from the meta-rig; no hand-patched
      half-generation; meta-rig retained for regeneration.
- [ ] Weights: Auto Normalize on during painting; finished regions
      locked; Clean + Limit Total run at the character's influence
      budget.
- [ ] Weight census passed: zero unweighted vertices, no unlisted
      orphan DEF- bones, no over-cap vertices, no non-DEF groups.
- [ ] IK/FK: legs IK by default; pole targets placed on every IK chain;
      switches done via snap operators only; stretch per character
      record.
- [ ] Rig gate evidence kept: validation sweep renders + adversarial
      renders (extreme twist/flex, pole abuse, mirrored poses) all
      inspected; failures routed to their owning stage.
- [ ] Retopology (when in scope) ran under a recorded bench
      (`lumen.retopo-bench`): modifier order, snap mode, and relax
      exclusion zones as recorded; re-run census reproduced; the
      no-exclusions damage case quantified, not eyeballed; census
      sidecar with the bench hash kept beside the shell.
- [ ] Joint table file + build script rebuild the rig deterministically;
      rebuild diff checked.
- [ ] Hub wiring respected: character decisions recorded in the hub
      record; no Blender-only rig features shipped silently.
- [ ] GPU runs pinned with the NVIDIA Vulkan ICD; connector limits
      stated honestly (census/render only — no connector edit tools,
      and the three candidate tools are future, not present).

## Intake addendum 2026-12-24 — Cage topology contract (Doctrine subsection)

Technique adapted clean-room from BYORig (MIT; its ComfyUI generation stage is excluded by estate doctrine — cage/audit discipline only), link intake 2026-12-24. Record: hatch `~/workspace/link-intake-20261224/RECORD.md`.

**Cage topology contract (before weights).** A deform cage is admitted to weight work only if its joint topology is built, not hoped for. (1) Every hinge joint (elbow, knee, finger) carries a diamond hinge construction — three loop rings on the outer side, one on the inner — so the joint has geometry to fold into instead of collapsing to a crease. (2) Every twist segment (forearm, shin, neck) carries at least four uniform axial rings; twist distributed over fewer rings shears. (3) Shoulder/armpit carries concentric buffer rings separating the arm's deformation field from the torso's. (4) Audit before weights, fail-closed: watertight where the archetype requires it, zero non-manifold edges/vertices, zero degenerate faces, quad ratio at the archetype's floor, and a landmark check that each named joint's rings sit at the measured joint positions. A cage failing the audit is rebuilt, not weight-painted around. (5) Garments fit outside the body surface by a named clearance offset and take their weights by sync from the body beneath them; a garment with independently invented weights will poke through at the first deep bend.

## Intake addendum 2026-12-24 — Learned auto-rig proposals and the skin audit

Technique adapted clean-room from SkinTokens / TokenRig (MIT code; checkpoints are model intakes under (1)), link intake 2026-12-24. Record: hatch `~/workspace/link-intake-20261224/RECORD.md`.

**Learned auto-rig proposals and the skin audit.** A learned auto-rigger is an oracle, never an authority: it may propose a skeleton and weights; admission is decided only by estate gates. (1) Gate the model first: weights/checkpoints pass the model-intake gate before first load, with provenance (source, licence, hash) recorded; an ungated model does not run. (2) Audit the proposal before the bend battery, on five named measures: bone containment (every bone segment inside the mesh volume it deforms), joint coverage (every deforming region within reach of a joint that should move it), skin sparsity (per-vertex influencing bones at or under the archetype cap), deformation smoothness (weight gradients free of single-vertex spikes), and cross-part bleeding (no weight shared between disconnected mesh parts). Any measure failing rejects the proposal whole — do not hand-repair a learned rig into admissibility; re-propose or rig by hand. (3) A proposal passing the audit still faces A10.1/A10.2 unchanged; the audit is a cheaper earlier gate, not a substitute. (4) Record proposer, checkpoint hash, and audit numbers in the rig's record, so a later deformation defect can be attributed to the proposal or to the hand work that followed it.

## Guardrails

- Preconditions: the route is chosen first — the parametric D-654 builder for fleet characters, Rigify only for a named special case the parametric route does not cover — and the Blender version is probed on primo before any gate relies on stated Blender behaviour.
- Forbidden: rigging a fleet character by hand in Blender where the parametric route covers it; shipping Blender-only rig features silently past the hub format; treating a zero-weight count alone as an A10.2 pass; admitting a learned auto-rig proposal that fails any of the five skin-audit measures.
- Stop conditions: the A10.1 bend battery or the A10.2 export census fails — the rig stops at that gate with the failing measure named; a cage failing the topology audit is rebuilt, not weight-painted around.
- Owner-escalation acts: none by default; graduating a candidate Blender-connector tool into a gate is a programme act recorded in the rig's record, not assumed here.

## Outputs

- Artefacts: the rig (skeleton and weights authored by construction from the foundry spec, or the Rigify special-case rig), the A10.1 rotation-from-rest battery result, and the A10.2 export census.
- Homes: the rig lands with the character's build record; export artefacts land in the hub format at the home the job names.
- Formats: skeleton and weights from the spec by construction; census and battery numbers quoted from the gate runs, not from the editor view.
- Verification: A10.1 (bend battery from rest) and A10.2 (export census) both run and pass; learned proposals additionally pass the five-measure skin audit before the battery.
- Failure output: the failing gate and measure named (weight-transfer class, cage-audit item, or census line) — never a rig shipped on a partial gate.
