# EstateCensusDump — the live-census method

Source: the authoring machine `records/`
(user commission 2026-12-06; seat the workstation
`~/app`, retained whole as the
standing-seat artefact). Pins : BepInEx **5.4.23.6**
(Mono arm), **6.0.0-be.793+dbc82f0** (IL2CPP arm), runtime
GE-Proton via umu-run, headless Xvfb.

## What the plugin dumps

`Project.CensusDump` (project-written) dumps at +25 s / +75 s /
+150 s after plugin start: every loaded Mesh asset with its
blendshape name list; every SkinnedMeshRenderer (GameObject name,
hierarchy path, active flag, mesh name, bone count, current
blendshape weights); per-scene GameObject totals and
component-type counts; every Animator with controller and current
clip names. Capture mode samples per-frame state (blendshape
weight vectors + per-bone local position/rotation) into
`runtime-capture/1` files with a provenance header (source title,
game version, Unity version, capture tool + BepInEx version,
evidence class `reference`).

## Read-only by construction — three layers, all required

1. **Construction**: the source calls only getter APIs; its sole
   writes are `System.IO` writes to its own output directory.
2. **Audit**: a grep of the source against a fixed mutation-token
   list (`SetBlendShapeWeight`, `SetActive`, `Instantiate`,
   `Destroy(`, `.name =`, `LoadScene`, transform setters,
   `SetParent`, `Play(`, `SetTrigger`, …) returns **0 hits** for
   CensusDump.cs. (The separate PlantControl.cs carries the
   expected hits — it is the control instrument, not the census.)
3. **Outcome**: the after-run sha256 manifest of the seat copy
   shows **0 of the shipped files changed or removed**; added
   files are enumerated and are exactly the BepInEx install,
   plugins, and census outputs. Of record: Mono copy 212 files
   before → 247 after, 0 changed, 0 removed, 35 added; the held
   original hashed after the trial is byte-identical to the
   copy's before-manifest.

## The planted control (PlantControl)

Output is believed only after the instrument is proven to read
state:

- **Control (a) — planted configuration**: PlantControl sets
  blendshape index 0 (`Heels`, statically pinned at 100.0) to
  **37.5** on every SMR whose mesh is `BunnyAkali_Stockings`,
  logging the plant. Baseline run: 44 instances, 0 at 37.5.
  Plant run: **44/44 at exactly 37.5**.
- **Control (b) — planted difference**: PlantControl renames one
  target GameObject (`…_PLANTED`). It occurs exactly once in the
  plant dump, zero times in baseline and static census; the
  diff-of-diffs is exactly the planted set and nothing else.
- **Static-instrument control**: the static census reproduces the
  programme's earlier independent totals exactly (792 meshes /
  1,712 SMRs on the Mono title) before any live comparison.

## The differential

Live dump vs static census of the same copy, diffed mechanically,
every disagreement enumerated into a named class:

- **Mesh blendshape sets**: exact agreement  — Mono arm
  785/785 distinct names, 405 = 405 channels, 0 mismatches;
  IL2CPP arm 171/171 names, 1,607 = 1,607 channels. Live-only
  names are the runtime-generated/primitive class (`""`, `Cube`,
  `Plane`, `Quad`, `Shared UI Mesh`, …).
- **SMR weight patterns**: agreement with enumerated classes —
  static-only groups (files/scenes the run never loaded),
  live-only groups (runtime-loaded bundles), and the one real
  runtime-vs-asset fact: the runtime zeroes blendshape weights on
  inactive outfit variants where the serialized asset carries
  dressed values (all-zero tuples absent from the static set).

## Boundaries of the proof

- One Mono title (Unity 6000.0.26f1) and one IL2CPP title
  (metadata v27.1) — the IL2CPP result is a v27-class beachhead,
  per-title verification required; v29/v31 metadata NOT RUN.
- Capture-mode weight *motion* was not observed in the trial
  window (idle scene, weights static); the weight-reading path
  is proven by control (a) instead. A moving-blendshape capture
  during an active performance remains a named follow-on.
- Outputs are evidence-class only, never gate input; nothing
  ships with any title.
