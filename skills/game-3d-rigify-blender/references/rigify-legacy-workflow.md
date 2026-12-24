# Rigify route (legacy / special-case) — reference annex

Moved verbatim from SKILL.md (2026-12-24, maintenance-suite SKILL_TOO_LONG cure). The section below is the original text, unedited.
## Workflow — Rigify route (legacy / special-case)

The stages follow the tutorial's chapter order, hardened into project
gates. Do not reorder stages 2–4: placement, then the roll gate, then
Generate. (Fleet characters do not enter this workflow — see Doctrine 0.)

### 1. Set up the meta-rig

- Enable the Rigify add-on by script (`addon_enable(module="rigify")` on
  the stock Blender Python API). Verify the enable succeeded; Rigify is a
  bundled add-on, not a pip package — if it is absent, stop and report,
  do not install anything.
- Add the Human meta-rig (`bpy.ops.object.armature_human_metarig_add()`)
  and scale/position it to the character, which stands in its bind pose
  (A-pose or T-pose, matching the mesh's own rest pose).
- The meta-rig is the *definition* rig: its bones carry `rigify_type`
  properties that tell Generate what to build. Do not rename meta-rig
  bones casually and do not delete bones Rigify expects — a missing or
  renamed bone is a Generate error, and Generate errors are stop
  conditions, not warnings.

### 2. Place the bones (per the Rigify Bone Placement Guide)

Placement rules — every one is checked before Generate:

- **Joints on pivots.** Every meta-rig joint sits at the character's
  anatomical pivot: shoulder ball center, elbow hinge, wrist, hip ball,
  knee hinge, ankle, plus the spine chain following the character's
  actual spine curve, neck at the skull base, head bone through the
  skull's center of rotation.
- **Bones inside the mesh.** Joint heads and tails stay inside the mesh
  volume at the joint they drive; a joint floating outside the silhouette
  deforms the surface around a pivot the character does not have.
- **Natural pre-bend in limbs.** Elbows and knees get a slight bend in
  their natural direction (knees a touch forward, elbows a touch back).
  A perfectly straight limb gives the IK solver no hint which way the
  pole points, and the generated rig can resolve the pole to the wrong
  side. This is the single most-skipped placement rule and the cause of
  most "my knee bends backwards" failures.
- **Heel bone on the ground contact.** The heel bone (`heel.02.L/R` in
  the stock meta-rig) sits at the heel's ground-contact point; foot roll
  in the generated rig is measured from it. A floating heel bone makes
  every foot roll pivot in the air.
- **Face and fingers only if the character needs them.** Include the
  face meta-rig bones and full finger chains when the hub character
  record calls for facial/finger control; a prop-grade character ships
  the simpler meta-rig. Scope is decided from the character record, not
  in the Blender session.
- **Place one side, symmetrize.** Place the `.L` side by hand, then use
  Edit Mode symmetrize for `.R`. Never hand-place both sides: asymmetric
  hand placement is unmeasurable drift between two supposed mirrors.
- **Suffix discipline.** Side suffixes are exactly `.L` / `.R`. Rigify's
  symmetry and generation logic keys off them.

Placement check (all must pass before §4 and Generate): meta-rig bone
set complete against the stock Human meta-rig for the chosen scope ·
every joint inside its mesh region · elbows/knees pre-bent in the
natural direction · heel bones at ground contact · one side symmetrized,
not mirrored by hand · no bone renamed outside the meta-rig's naming
contract.

### 3. Pose-check the placed meta-rig

- In Pose Mode, flex each placed joint a few degrees and confirm the
  mesh region it will drive is the region it sits in (a shoulder joint
  placed in the neck shows up here, cheaply, instead of after Generate).
- Return the meta-rig to its exact rest pose before continuing. The
  joint table (Determinism) is recorded from rest, never from a posed
  state.

### 4. THE BONE-ROLL GATE

Bone roll is the rotation of a bone around its own long (local Y) axis.
It decides which local axis a joint bends around. Rigify inherits the
meta-rig's rolls into the generated rig's deform bones, so a wrong roll
placed here is baked into every pose the rig ever makes.

**The discipline:** every bone's roll is aligned so that bending and
twisting happen around the bone's natural local axes — a limb bone's
local X/Z axes square to the plane the joint actually hinges in, and a
twist rotates around the bone's own length, not around some diagonal.

**The check (per limb chain, and spot-checked on spine/neck/head):**

1. Edit Mode: select the armature, turn on **Armature → Viewport
   Display → Axes** so every bone's local axes are drawn. Read the axes
   against the joint's hinge plane. A hinge joint whose local axes sit
   diagonal to its bend plane fails on sight.
2. Pose Mode rotation probe: select the bone, press **R**, then press
   the axis key **twice** (e.g. `R`, `X`, `X`) — the second press
   switches the rotation to the bone's *local* axis. Drag and watch:
   rotation must be a clean twist/bend around that local axis. If the
   bone orbits, wobbles, or bends in a plane the joint doesn't have,
   its roll is wrong.
3. Fix rolls in Edit Mode on the meta-rig (Bone Roll operations:
   recalculate roll for a selected chain, or set roll numerically for a
   single bone), then re-run steps 1–2. Rolls are fixed at the meta-rig
   stage so Generate inherits the fix; patching rolls on generated
   deform bones is a last resort and is recorded as such.

**What a failed roll looks like downstream** (why this is a gate, not a
preference): forearm twists collapse into candy-wrapper deformation ·
elbows and knees bend around a diagonal and shear the mesh · IK poles
sit off-plane and limbs corkscrew when the pole is dragged · mirrored
poses stop mirroring, because the two sides' rolls disagree.

**Gate rule:** no Generate until every limb chain passes the axes
reading and the local-rotation probe. The audit result (chains checked,
failures found, fixes applied) is recorded in the task's report; "rolls
looked fine" without the probe is not a pass.

### 5. Generate, then customize

- Run Generate (`bpy.ops.pose.rigify_generate()`) from the meta-rig.
  Any error stops the build — read it, fix the meta-rig, regenerate.
  Never hand-patch a half-generated rig.
- The generated rig has three bone families: **controls** (what the
  animator touches), **DEF-** deform bones (what the mesh binds to), and
  mechanism bones (never touched by hand). Weight painting binds to
  DEF- bones only; animation keys controls only.
- Customization happens on the generated rig's control layer: control
  shapes, bone-group colors, property defaults (§7), and any added
  props/attachments. Keep the meta-rig beside the generated rig in the
  file — regenerating after a placement fix must stay possible.
- Rigify tip worth its own rule: **regenerate freely.** Because the
  meta-rig is scripted data, regenerating after a fix is cheap and
  safe. A rig that its author is afraid to regenerate is a rig whose
  real definition lives in unrecorded manual edits — a doctrine
  violation (§Doctrine 2), fixed by moving those edits into the script.

### 6. Weight painting

Bind the mesh to the generated rig's DEF- bones (Armature modifier,
vertex groups per DEF- bone). Auto-weight (parent with automatic
weights) is a *starting point only*; every production rig gets a manual
audit pass.

**Settings and features that actually matter:**

- **Auto Normalize: ON** while painting. It keeps each vertex's total
  influence at 1.0 by redistributing as you paint, so adding weight to
  one bone removes it proportionally from the others. Painting without
  it produces over-weighted vertices that bulge and under-weighted ones
  that lag.
- **Lock groups you are not painting.** Lock (padlock) the vertex
  groups that must not change; with Auto Normalize on, redistribution
  then flows only among unlocked groups. Locking is how a finished
  region stays finished.
- **Falloff discipline.** The brush falloff curve is the joint's
  softness contract: a smooth, wide falloff across hinge joints
  (elbow/knee/shoulder), tighter across near-rigid spans. Use the
  Blur/Smear tools to even out transitions instead of repainting, and
  the Gradient tool for even ramps along a limb.
- **Clean and limit.** Run weight Clean (remove influences below a
  small threshold) to kill stray specks of weight — one vertex at 0.01
  on a distant bone is a spike in an extreme pose. Run Limit Total to
  cap influences per vertex at the hub/export budget (4 unless the
  character record says otherwise).
- **Symmetry painting.** Paint one side with X symmetry for symmetric
  characters, matching the symmetrize rule in placement (§2).

**Coverage census (pass/fail, run on the finished bind):**

- Every vertex of every skinned mesh has total weight ≈ 1.0
  (normalized). **Zero unweighted vertices** — an unweighted vertex does
  not follow the rig at all and tears the surface the first time its
  neighbors move.
- **No orphan DEF- bones:** every DEF- bone either carries weighted
  vertices or is on a recorded exception list (a bone that exists for
  export structure, not deformation). An unlisted empty bone means a
  region was never painted.
- No vertex exceeds the influence cap after Limit Total.
- No vertex group exists for a bone that is not a DEF- bone.

### 7. IK vs FK conventions

Rigify limbs are switchable IK/FK systems; the conventions below are
the project defaults on the generated rig:

- **Legs default to IK.** Feet stay planted; the body moves over them.
  IK is the default for any weight-bearing or ground-contact chain.
- **Arms default to FK for gestural animation, IK when the hand must
  plant** (leaning on a surface, holding a fixed prop, pushing). Set
  the default per character in the script, not per session.
- **Pole targets are mandatory on IK chains.** Every IK limb has its
  pole control placed in the natural bend direction established in §2
  (knees forward, elbows back/down). A chain without a placed pole is
  an unfinished chain — its bend plane is whatever the solver guesses.
- **Pole placement is also a pre-posing authoring step (Night
  School Plan 16, P3-3, widening Plan 01 T-03; landed
  2026-11-30).** In any IK-assisted authoring pass, place each
  chain's pole deliberately — legs AND arms — BEFORE posing
  that chain; a pole left at its default is an unposed limb
  waiting to flip. This governs authoring scenes, not the
  fleet skeleton (the fleet stays FK — the seam Plan 01 T-03
  already draws). Provenance: the repair recorded this
  amendment against Plan 01's TECHNIQUE in the programme
  `runs/` tree, which no longer exists on either machine;
  re-landed here from Plan 16's surviving PASS3-REBUILD text
  (§P3-3). See `records/`.
- **Snapping discipline.** Switching IK↔FK mid-animation goes through
  Rigify's snap operators (snap FK to IK / IK to FK) so the pose does
  not pop. Hand-eyeballing the other chain into place is a defect:
  it guarantees a visible pop on the switch frame. Keys go on both the
  switch property and the snapped pose, on the same frame.
- **Stretch stays off unless the character record calls for it.**
  Stretchy limbs are a style decision recorded in the hub character
  record, not a default toggled in a session.

### 8. The rig gate: half validation, half adversarial

A rig is finished when it passes both halves. Every case is posed by
script, rendered to a still (connector `render-frame` on the workstation), and
the stills are kept as gate evidence.

**Validation half (the rig does what it should):**

- Neutral/rest pose renders clean from front, side, and back.
- Range-of-motion sweep: each joint through its anatomical range in
  steps (shoulder flexion/abduction/rotation, elbow, wrist, spine
  bend/twist, neck, knee, ankle, jaw/fingers if present) — deformation
  stays smooth, volume is kept, no candy-wrapper at combined
  bend+twist.
- Weight census (§6) passes in full.
- Connector `blend-census` on the saved file: armature bone counts,
  shape keys, and actions read as the build script says they should.

**Adversarial half (try to break it):**

- Extreme twist: forearm and upper arm at maximum twist in both
  directions; shoulder overhead *plus* twist; spine at maximum bend
  *plus* maximum twist, together.
- Extreme flex: elbow and knee at full closure; deep crouch with feet
  planted (IK poles under load); head at combined extremes.
- Pole abuse: drag each IK pole across its chain's plane and confirm
  the limb follows without flipping or corkscrewing (a flip here is a
  §4 roll/placement failure surfacing late — send it back to §4, do not
  patch it in weights).
- Asymmetry attack: mirror every passed pose; the mirrored pose must
  deform identically. Asymmetric failure indicts placement symmetrize,
  rolls, or symmetry painting — in that order.
- Zero-and-spike hunt: pose with every control at its limit
  simultaneously, then inspect the known tear sites (armpit, groin,
  elbow/knee creases, neck) for spikes from stray weights the census
  thresholds let through.

Failures route back to the stage that owns them (placement → §2, roll →
§4, weights → §6). A failure patched at a later stage than its owner is
recorded as debt in the task report.
