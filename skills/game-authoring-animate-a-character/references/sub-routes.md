# Sub-routes in full

### Sub-routes (name them in the brief when used)

- **Pose library** (B, H3): pose records are one-frame clips;
  apply, blend, flip (flip driven by the rig's versioned
  symmetry table). Blocking vocabulary for everything downstream.

- **Drawn pose sheets** (D, the Seahawk meeting point): a
  hand-drawn sheet, one pose per named layer group, is posed in
  3D on the rig and stored as pose records whose provenance
  cites sheet plus layer. Drawn timing charts map to key cadence
  and tangents at blocking time. No automatic drawing-to-pose
  inference: a vision model may only ever be an op-logged
  proposer whose output a hand freezes.

- **Retargeting** (B, H5): external motion (BVH, engine humanoid
  spaces) enters only through a named converter holding a
  versioned chain mapping plus retarget pose. An unmapped joint
  is a typed refusal, never a skipped channel. Silent
  name-matching is forbidden.

- **Motion Matching / pose search** (B, H7; proven as a
  mechanism 2026-12-04, industry-methods lane 6): locomotion
  assembled from a pose-search database over frozen clips on
  ONE characterisation — every frame a candidate, indexed by
  future root trajectory (+10/+20/+30 f, root-local) + FK foot
  pose/velocity, z-normalised per feature. Query re-runs on a
  fixed cadence; the continuing segment is the zero-pose-cost
  candidate (continuation bias); winners are root-integrated
  (deltas replayed, yaw-aligned — absolute root positions are
  never copied) and slerp-stitched, then frozen to
  motion-clip/2 like any other clip. Binding rules learned by
  measurement: (1) a database **admission screen** is part of
  the method, not cleanup — frames whose horizon window leaves
  physical bounds (hip height, foot penetration) are excluded
  as candidates, the Pose Search "Exclude From Database"
  analogue; (2) quality is bounded by corpus coverage and
  cleanliness, not by tuning — a starved database ratchets its
  few admissible segments; (3) the FK convention is the project
  solver's (parent × key, rest offsets from inverse bind) —
  rest-local rotations are NOT identity on the legs, so a
  glTF-style FK silently breaks; validate FK with a rest-
  reproduction control before any census. Prototype + numbers:
  `records/`.

- **Shader animation** (B, H6): WGSL modules frozen into the
  clip or the character's presentation profile for what curves
  do not reach — vertex displacement, skinning and morph
  assists, procedural secondary motion. The only time input is
  the integer tick; a wall-clock-shaped uniform is a contract
  refusal. Shader output is presentation only: nothing it
  computes may enter sim state, a save, or a state hash.

- **VAT bake** (B, from H6): a frozen clip may be baked to
  vertex animation textures for rig-less consumers. The bake is
  derived, carries the clip's hash, and records its quantization
  as its loss. Edit the clip and re-bake; never paint a VAT.

- **Part-set puppet assembly** (2D, Spine-class): separated
  part images plus one assembled reference are assembled by
  evidenced proposers — feature-matched placement with
  per-part inlier evidence, occlusion-evidenced draw order
  (tooled: `puppet_draw_order_derive`), and correction rounds
  recorded as original/delta/final adjustment records
  (validated by `puppet_adjustment_validate`) — under the
  construction grammar of `game-2d-author-weighted-mesh-puppet` §2A.
  Proposals are gated like any other route's output; a part
  that matches nowhere is a named failure, never a guess.

- **Reference video** (any route): img2video and studied clips
  feed timing and grammar study only (`media-img2video-produce`,
  `game-motion-extract-grammar-atlas`). Their pixels never ship.
