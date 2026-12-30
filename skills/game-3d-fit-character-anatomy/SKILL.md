---
name: game-3d-fit-character-anatomy
description: >-
  Fit and verify a 3D character's anatomy against references (photos,
  drawings, scans, or a design spec) on the project's Rust stack: establish
  the deliverable class and evidence set, lock identity in the lumen
  foundry spec, measure the built model with fathom's mesh censuses in
  BOTH directions, separate pose from identity, probe one spec parameter
  at a time from a restored checkpoint, and close with a named verdict
  (Pass / Rework / Unverified) per anatomy class. Use when a character
  build must match a reference, when a fit's quality is in question, when
  proportions, face panel, hands, feet, or contours are being corrected,
  or when a closure census needs the character classes reconciled.
  Trigger keywords: fit character anatomy, character likeness, foundry
  spec fit, two-direction fit, reverse gaps, section measurement,
  probe a proportion, face panel fit, A10 gates, character census.
metadata:
  origin_lane: humanoit-re-20261220
  covers_tools: ["inspect_gltf_model", "census_gltf_geometry", "census_glb_rigpack", "census_vrm", "verify_vrm_humanoid"]
  generated_from: humanoit RE intake 2026-12-20 (clean-room adaptation; see references/provenance.md)
---

# Fit character anatomy — evidence first, both directions, one probe at a time

> The operating surfaces are the sibling skills
> `ai-mcp-mcp-skill-over-mcp-async-drive-lumen-sprite-to-3d` (the
> parametric factory: foundry spec, build, Fac_ panel, R-6 springs,
> A10 gates) and `ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-meshes`
> (the census instruments), plus the fit instruments `lumen-fit`
> (lumen `crates/lumen-fit`; torogao twin `torogao-fit`,
> torogao `crates/torogao-fit` — same operations, each engine's own
> tree). This skill is the fitting method that runs on them. Every
> operation it calls is project tooling in our own editors and CLIs:
> no foreign editor operation and no paid generation route is used
> anywhere in the method; a proxy, when one is needed at all, comes
> from project generation (wai) and stays demoted under the proxy
> rule. Provenance: references/provenance.md.

## The honesty contract (governs every step)

- A measurement is evidence, never a likeness percentage. No census
  number, overlap score, or distance mean may be reported as "how
  close" a character is. The verdict comes from inspected comparison;
  numbers direct attention.
- A fit measured in one direction only is unproven. Forward agreement
  (model → reference) can be excellent while whole regions of the
  reference are uncovered. Both directions or the class is Unverified.
- Pose is not identity. A pose offset baked into an identity spec
  corrupts every future pose; pose corrections live in the pose layer.
- Missing evidence is named, never filled in. Occluded, unseen, or
  unmeasured is Unverified — a plausible guess recorded as a
  measurement is a fabrication.
- Every verdict report names the strongest remaining miss first.
  A verdict without its strongest miss is incomplete, whatever
  class it closes.

## Step 1 — Name the deliverable and assign the evidence

Deliverable classes have different acceptance tests; pick one before
touching a parameter: a still, an editable identity, a posed project,
a moving rig, a library item. Record origin, spec, preset, and
revision; preserve a recoverable copy of the current build.

Assign every reference exactly one job — shape, pose, gaze, pigment,
or motion — and hold one view out of the fit entirely; it is the
check, not an input. Treat occlusion as missing evidence. A mirrored
crop or a second crop of the same image adds no depth. Check whether
the apparent left side is the subject's right before assigning any
side-specific parameter.

Refusal: if no view can be held out, proceed but mark every resulting
verdict Unverified (single-evidence fit).

## Step 2 — Lock identity in the spec, then build

Identity lives in the foundry spec and nowhere else. Establish the
broad proportions first (stature/frame class, torso set, limb set,
head-neck set — the census classes of the adaptation map), then local
contours. Build through the factory route (sibling skill): parametric
build, Fac_ panel completion by panel algebra from the character's own
deltas, R-6 springs, and export GLB-first. A parameter that cannot be
expressed in the spec does not get smuggled into the mesh by hand; it
is named as a spec gap.

## Step 3 — Measure both directions

Census the exported GLB with fathom: `inspect_gltf_model` for
structure, `census_gltf_geometry` for measured geometry (bounds,
components, manifold census), `census_glb_rigpack` when a population
of builds is being compared, `census_vrm` / `verify_vrm_humanoid` for
VRM artefacts.

For any reference surface (scan, proxy, or prior build), report
agreement per region in both directions — model-to-reference and
reference-to-model — as mean and p90, with regressions listed. The
instrument of record is `lumen-fit agree <model.glb> <reference.glb>`
(torogao side: `torogao-fit agree`): it samples every model vertex
against a BVH over the reference (and vice versa) and reports mean /
p90 / max per mesh region in both directions, deterministically. A
region present in the reference and absent in the model is a miss
even when the forward mean is small; the classic case is a limb folded
against the torso reading as agreement forward while its reach is
wholly uncovered in reverse.

Proxy rule: a reconstruction or proxy answers exactly one named depth
question (a skull depth, a heel relationship, a nape contour). It is
never identity evidence. Regions a generator typically invents —
sealed nostrils, fused digits, invented ear depth, merged fabric — are
excluded from measurement by name.

## Step 4 — Measure sections before reshaping

For a contour dispute, take ordered cross-sections in millimetres
through the feature row on both the reference and the build, with the
same endpoints, direction, and physical span. The instrument is
`lumen-fit sections <model.glb> --band <y0>:<y1> --mesh <scope>
--compare <reference.glb>`: scope the band to the body meshes that
own the contour (an unscoped section reads arms, hair, and garments
as body width), and read the hull circumference — the tape around the
scoped geometry — with its peak height. Compare the peak's
location as well as its magnitude; a peak sitting at the strip's
boundary means the strip is too narrow — widen it before concluding
anything. Check adjacent sections after every change: a correction
that fixes one row by moving its neighbour is a trade, and trades are
reported as trades.

## Step 5 — Probe one parameter at a time

Read the parameter's live metadata first (units, limits, locks) —
the same control family can mix percentages and millimetres. Spec
reads and writes go through the guarded operations: `lumen-fit
spec-get <spec.json> <dotted.path>`, and `lumen-fit spec-set
<spec.json> <dotted.path> --expected <current> --value <new> --min
<lo> --max <hi>` — a write whose expected current value does not
match, or that breaches the parameter's limits, is refused outright.
From a single checkpoint, change one spec parameter, rebuild, and
measure every tracked feature, including the ones meant to stay put.
Restore the whole checkpoint between probes: writing back a single
value can leave pins, layers, or panel state behind, so a "restored"
build is verified, not assumed — the checkpoint identity is
`lumen-fit spec-hash` (byte SHA-256 plus canonical body hash), and
the restore is proven when the hash of the restored spec equals the
checkpoint's.

When several parameters couple, build the candidate from measured
responses: one distinct trial value per parameter from the same
baseline, every feature measured per trial, then a bounded step that
respects the probed distances, with regressions and no-response
parameters flagged. The step is computed by `lumen-fit propose
<responses.json>`: bounded least squares over the measured response
matrix, clamped per parameter, with no-response parameters named
and the residual reported before and after. A predicted improvement
below measurement repeatability is noise; the propose report says
so (`below_repeatability`) and the method stops there.

## Step 6 — Sweep motion before believing a surface pass

Surface agreement does not certify motion. Run the factory's motion
gates on the fitted build: the A10.1 bend battery and the panel gates
(A10.2 export census closes the set). For expression and morph
targets, the instrument is `lumen-fit sweep <model.glb> --target
<name> [--mesh <scope>]`: it drives the target 0→1 and reports, per
step, projected area, true surface area, and two fold signals —
projected-winding flips among non-degenerate triangles (diagnostic)
and 3D normal reversals (a fold-through under a linear blend; this
is the gating signal), plus a collapse flag. A target no in-scope
primitive carries is a setup failure, never a silent pass. Inspect
the frames between keys, loaded contacts, and the weakest
transition — a blink, a jaw opening, a toe lift — at the phase most
likely to fail, not the average frame. A collapse or reversal
anywhere in the sweep is Rework for that class even with a perfect
neutral fit.

## Step 7 — Verdict per class, strongest miss first

Close each anatomy class (proportions, contours, face panel, hands,
feet, hair mass, surface) with exactly one verdict:

- **Pass** — the requested output was inspected against the held-out
  evidence with no visible discrepancy in scope.
- **Rework** — a visible error, named by location and difference.
- **Unverified** — the evidence to judge does not exist; name what is
  missing.

Report the strongest remaining miss first (honesty contract). A
build is only as closed as its weakest class.

## Stylization note

Shape, head, and fill (render style) are three independent choices;
record them separately. A fill change is not an anatomy change and
must not move any anatomy verdict. Fitted parameter values from one
character are landmarks for that character only — never paste another
character's values over a different identity.

## Failure modes (named refusals)

- **one-direction-fit** — agreement reported from model→reference
  only. Refuse the claim; run step 3 in full.
- **score-over-picture** — a metric improves while the inspected
  comparison worsens. Restore the checkpoint; the hypothesis is wrong.
- **pose-in-identity** — a pose offset found inside the identity spec.
  Move it to the pose layer and rebuild before judging anatomy.
- **write-back-residue** — a probe's restore leaves pins, layers, or
  panel state changed. The checkpoint is not restored until verified.
- **proxy-as-identity** — a generated proxy used as likeness evidence.
  Demote it to its one named depth question.
- **borrowed-values** — another character's fitted values applied to
  this identity. Refuse; fit from this character's evidence.
