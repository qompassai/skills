---
name: game-2d-build-mesh-avatar
description: >-
  Turn one illustration into a live 2D mesh avatar the project way: a
  coordinate-accuracy self-check before any rig placement, zoomed-grid rig
  drafting in source-image coordinates, layered mesh construction (inpainted
  base, per-part layers, hair mask, eye curves), drawn expression and vowel
  variants as sprite swaps layered over mesh deformation, a fixed-pose
  motion review as the authoring gate, deformation and temporal quality
  metrics (flipped triangles, area ratio, vertex jitter), and a validated
  single-file avatar bundle whose format separates the playable artefact
  from the editable one. Use when building a Live2D-class avatar from a
  single illustration for lumen or a Loaf surface, designing an avatar
  bundle format, or reviewing a mesh avatar's rig quality. Trigger
  keywords: mesh avatar, single illustration avatar, layered 2D rig,
  .mavatar, expression variants, lip sync avatar, live avatar.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  category: animation-motion
  content_label: sfw
---


# Mesh Avatar — one illustration to a layered, live-driven 2D avatar

The single-illustration branch of the project's 2D puppet work: an
illustration becomes a **layered mesh rig** — parts cut into layers over an
inpainted base, deformed by parameters, swapped with drawn variants for
expressions and vowels, driven live by numeric motion values — and ships
as **one validated bundle file**. Construction grammar for parameter-and-
deformer puppets lives in `game-authoring-author-cubism-inochi2d`; bone-skinned
part-set puppets in `game-2d-author-weighted-mesh-puppet`; loop cadence in
`game-nsfw-grammar-author-tweened-puppet-loops`. This skill owns the single-image intake, the
layer-build discipline, the review gate, and the bundle-format design
lessons. It is the authoring end of the live-avatar line that lumen
performs.

**Provenance.** Adapted clean-room from shinshin86's `mesh-avatar-studio`
(github.com/shinshin86/mesh-avatar-studio, MIT, © 2026 Yuki Shindo; seat
read 2026-12-16, LICENSE verified MIT from the seat's own file). The
method, format shape, and metrics are re-expressed in project terms; no
upstream code, editor, or text is carried. Two carve-outs are named under
Non-transfers and bind every use of this skill.

## Doctrine bindings

- **Identity lock is Step 0.** The illustration is the character's keeper
  reference for this branch; an illustration that is not the admitted
  character does not get rigged (`game-authoring-animate-a-character`).
- **Dual usability.** The agent authors by code (a rig file of named
  fields and coordinates), the human corrects by hand (dragging control
  points over the image with live preview), and the bundle format — not
  either tool — is the artefact of record. A rig only an agent can adjust,
  or only a human can, is incomplete.
- **Expression is proven by mechanism (Rule 10).** This branch has two
  expression mechanisms and the record must say which one carries each
  expression: **mesh deformation** (parameters bend the drawn parts) or
  **drawn-variant swap** (a separately drawn eye/mouth image replaces the
  deformed one). A blink that is a drawn closed-eye swap and a blink that
  is a lid deform are different claims with different failure modes.
- **The source image stays home.** The illustration and everything derived
  from it live in the character's project folder. Nothing is sent to an
  external image service except by the user's explicit per-avatar
  decision (see Variants); there is no pre-consent flag, no unattended
  upload, and no approval shortcut of any kind in this workflow. Every
  tool request in this pipeline is reviewed by a human or by the lane's
  normal gate — an auto-approve mode is never enabled, inherited, or
  recreated.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-2d-build-mesh-avatar/SKILL.md (~4140 est. tokens)
