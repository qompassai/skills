---
name: game-authoring-run-mocap-pipeline
description: >-
  End-to-end project character pipeline from an admitted concept to a gated,
  mocap-animated GLB: concept confirmation gate, mesh intake and clean-up,
  binding to the 66-bone humanoid rig of record, Mixamo-class FBX retargeting
  with T-pose to A-pose compensation, weapon-hand mirroring, off-axis yaw
  re-zeroing, per-clip loop/death handling and size-scaled walk tuning, Verlet
  secondary-motion baking for cloth and tails, a socket-transform tuner
  pattern, and a deterministic GLB contract gate (required clips, bones,
  active rotation channels, clean action names) before any character ships.
  Use when taking a new character from concept or raw mesh to a rigged,
  retargeted, contract-gated GLB, or when a retargeted clip clips the torso,
  swings the wrong hand, faces off-axis, or collapses wrongly on death.
  Trigger keywords: mocap pipeline, retarget, Mixamo, 66-bone rig, GLB
  contract, cloth bake, weapon socket, T-pose A-pose compensation.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  category: animation-motion
  content_label: sfw
---


# Mocap Pipeline — concept to contract-gated, mocap-animated GLB

The project's end-to-end chain for a character that arrives as a concept or a
raw mesh and must leave as a rigged, animated, gated GLB. This skill owns
the **chain and its retarget/contract discipline**. It does not re-teach the
stages other skills own: identity and art governance belong to
`game-character-produce-character-art`, the Blender build loop to
`game-3d-drive-blender-authoring-loop`, rig construction to `game-3d-rigify-blender`,
route selection and the shipping gate stack to
`game-authoring-animate-a-character`, and cloth/hair grooming to
`game-character-groom-cloth-first`. This skill sequences them and adds the two
things they do not carry: the retarget recipe and the GLB contract gate.

**Provenance.** Adapted clean-room from henney1000's
`3d-character-mocap-pipeline` (github.com/henney1000/3d-character-mocap-pipeline,
MIT, © 2026 henney1000; seat read 2026-12-16, LICENSE verified MIT from the
seat's own file). Every stage is re-expressed in project terms and re-pointed
at project benches; no upstream script, template, or text is carried.

## Doctrine bindings

- **Identity lock is Step 0.** No stage runs on a character whose identity
  is not locked against its keeper references (`game-authoring-animate-a-character`).
  The upstream pipeline's human confirmation gate before any 3D spend is
  the same instinct, kept here as a hard gate, not a courtesy pause.
- **Shipped animation is code (D-1397).** Retargeted and baked motion is
  frozen into the clip/spec record with its hash; the GLB is an export of
  that record, judged on the artefact (export census), never in the editor.
- **Project Blender of record.** The upstream pipeline targets Blender 4.2;
  the project build is 5.3 (official build, IK rule — see
  `game-3d-drive-blender-authoring-loop`). Every recipe below must be re-proven on
  5.3 on its first project run and the result recorded; version drift is a
  named risk, never an assumption.
- **No silent substitution.** If a mesh source or a clip fails, stop, name
  the failure, and let the lane choose the next source. Never fall back to
  procedural primitive blockouts and present them as the character.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-authoring-run-mocap-pipeline/SKILL.md (~3414 est. tokens)
