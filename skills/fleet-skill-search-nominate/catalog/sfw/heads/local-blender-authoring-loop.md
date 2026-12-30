---
name: game-3d-drive-blender-authoring-loop
description: "Drive one character artefact through the project's Blender pipeline end to end: intake census of the mesh, the producing lane's correction applied by hash, measured joints and deterministic capsule-field weights, a rotation-from-rest battery on a trustworthy harness, studio QA renders (Cycles CPU / F3D routes), export census, and a bounded iteration loop that STOPS at the identity/eye gate — the loop never self-approves. Use when taking a TRELLIS or sculpted character mesh to a gated, rigged candidate in Blender, or when running the Prima-proven authoring loop on a new character artefact."
metadata:
  category: scene-3d
  content_label: sfw
---


# Blender Authoring Loop — one agent-driven flow from mesh to gated candidate

Wire the project's separately-commissioned stages — TRELLIS mesh, the
head-pose correction of record, the scripted-rig discipline
(`game-3d-rigify-blender`), the face-plausibility gate — into ONE loop that
drives Blender headlessly end to end, iterates against its own renders
under deterministic gates, and **stops at the identity/eye gate**. The
loop never self-approves; the user's eye is the final verdict.

Proven by the Prima bust proof run, 2026-12-16 (lane of record: hatch
`~/workspace/blender-authoring-loop-20261216/`, RECORD + RUNBOOK there;
driver scripts in its `driver/`).

## The loop

1. **Intake census decides scope.** Hash-verify the input GLB against its
   producing lane's record; census counts/layout; test what the artefact
   actually is (the proof artefact was a bust on a base slab — no limbs —
   so the skeleton was the axial chain, not a humanoid). Never rig anatomy
   the artefact doesn't have.
2. **Correction by the record, gated by hash.** Apply the producing lane's
   correction transform verbatim (script copied, hash-checked); the
   derived position + index sha256 must equal the lane's record exactly.
3. **Measured joints, deterministic weights.** Bone positions from
   per-band mesh centroids anchored to the correction's landmarks.
   Weights: segment-proximity capsule field (inverse-square), an absolute
   floor (raw < 2.0 → 0 — kills far-field smear the relative cutoff alone
   leaves on wide bases), 1%-of-max relative cutoff, top-4, renormalised.
   Census gate: zero zero-weight verts, mass on every bone.
4. **Reproduce the gate instrument before trusting it.** Any face/pose
   gate borrowed from another lane must first reproduce that lane's
   recorded value on the UNMODIFIED artefact (the ray-grid face gate:
   12.93° vs 13.1° of record) — spatial windows are not material-tracked
   under weighted transforms, so an unvalidated instrument convicts the
   wrong thing.
5. **Build in Blender from the arrays, not the importer.** The glTF
   importer drops unreferenced positions and remaps vertices; external
   weights then misalign silently. Construct the mesh from the GLB
   buffers (foreach_set) so vertex order == accessor order. Assign
   weights by quantised scalar levels (VertexGroup.add takes a scalar;
   1024 levels). Roll-align each bone by measured grid search and report
   deviation against the geometric floor for its direction, not against 0.
6. **Battery with a trustworthy harness.** Rotation-from-rest poses read
   back on the evaluated mesh (rigid-fit residual on the top-weight
   sample; cross-talk on the others). Set poses absolutely; **reset via
   `matrix_basis = Identity`** — resetting via `pb.matrix =
   bone.matrix_local` in a loop plants compensating bases in child bones
   (the setter reads stale parent matrices) and manufactures false
   convictions. When a battery number looks wrong, best-fit the actual
   rotation from the evaluated sample before believing either side
   (diag_pose pattern).
7. **Render and read.** QA frames in the studio of record (clay,
   Cycles CPU); face-plausibility checklist on crops at viewing size and
   ≥6× (untextured artefact: the clay pass is the only pass — say so);
   export census on the skinned GLB (joint names, row sums == 1, zero
   zero-weight rows — the neutral_bone trap).
8. **VRM is a measured attempt, not a promise.** Two stacked gaps, both
   named in the proof record: the VRM add-on 4.2.2 manifest caps Blender
   ≤ 5.2.0 (project Blender is 5.3.0; a seat-local copy with the cap
   relaxed enables and registers — proven), and VRM 1.0 requires 15
   humanoid bones including arms and legs, which a bust does not have
   (the project writer torogao-vrm enforces the same completeness and
   additionally needs a governed permission profile). Never fake limb
   bones into empty space to satisfy an exporter.
9. **Bounded iteration, kept evidence.** ≤ 3 rounds; a round runs only on
   a named conviction with a named knob. Every round's frames, battery,
   rolls, weights stay in the lane home; superseded measurements are
   struck through in the record with their corrections.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-3d-drive-blender-authoring-loop/SKILL.md (~2904 est. tokens)
