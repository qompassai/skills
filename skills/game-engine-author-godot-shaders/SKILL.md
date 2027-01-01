---
name: game-engine-author-godot-shaders
description: >-
  Portable shader-effect recipes rewritten for the project's WGSL/GLSL
  surfaces: alpha-scissor and alpha-hash dissolve, per-instance
  hit-flash without breaking batching, triplanar projection for
  UV-less geometry, wind sway in the vertex stage, depth-based
  screen-space effects, and the cost rules behind them (branchless
  selection, vertex-before-fragment work, no macro toggles). Use when
  porting an effect seen in a Godot project, or authoring one of these
  effects for ~/app Extends local-vfx-* and
  media-particles-dissolve. Trigger keywords: dissolve, hit-flash,
  instance uniform, triplanar, alpha scissor, alpha hash, wind sway,
  screen-space effect, depth reconstruction.
license: Apache-2.0
metadata:
  domain: game-development
---

# Shader Effect Recipes — project WGSL/GLSL form

## Source

Adapted in the project's own words from the `godot-shaders-basics`
skill in the the workstation Godot skills pack (`~/.godot/skills`
on the workstation, a the workstation path), reviewed in the authoring machine
`records/` (CENSUS.md, verdict
ADAPT-AS-SKILL, rank (c)2). Licence: none found anywhere in the source
pack; treated as most permissive under the project NO-LICENCE standard; the terms ledger records "licence: none
found". Recipes are re-expressed for project shader surfaces; no source
shader code is copied.

## Purpose

Studied Godot titles use a small set of effect mechanisms repeatedly.
Each mechanism below is stated as what it does, why it is cheap or
correct, and what breaks if it is done the naive way — so it can be
rebuilt on project surfaces and recognised in RE reading.

## The recipes

- **Dissolve by threshold, cut by scissor.** Compare a noise value per
  fragment against a uniform progress value; on the losing side,
  cut the fragment with an alpha-scissor/hash test instead of
  blending. Cut fragments still write depth, so the dissolving object
  keeps casting shadows and occluding correctly; a blended dissolve
  does neither and sorts badly. An emissive band near the threshold
  sells the burn edge.
- **Hit-flash as a per-instance value.** A flash (white-out, tint) is
  one float or colour carried per instance, read by a shared shader.
  Duplicating the material per enemy to vary the flash destroys
  batching; a per-instance uniform keeps one draw call for the crowd.
  Any per-entity shader variation in project work follows this rule.
- **Triplanar projection for UV-less surfaces.** Project the texture
  from the three world axes and blend by the surface normal's axis
  weights. Cliffs, rocks, and generated geometry with no authored UVs
  get continuous texturing with no seams at the cost of three samples.
- **Wind sway in the vertex stage.** Displace vertices by a world-space
  noise/sine field, weighted by a per-vertex bend factor (zero at the
  root). Because the field is world-space, neighbouring plants sway
  coherently. Fragment-stage sway is both slower and incoherent.
- **Screen-space effects read the frame, not the scene.** Pixelation,
  vignette, and depth-based fog/water reconstruct what they need from
  the colour/depth buffers and screen coordinates. Depth-to-world
  reconstruction must respect the target API's depth convention
  (reversed-Z where applicable) or near-plane geometry clips wrongly.
- **Global interaction values are uniforms, not per-object state.**
  A player position that flattens grass is one shared uniform updated
  once per frame, read by every foliage instance.

## Cost rules (apply to every shader, project-wide)

- Prefer arithmetic selection (`mix`/`step`/`smoothstep`) over
  data-dependent branching in fragment code.
- Never compare floats for exact equality; use an epsilon band.
- Do work in the vertex stage whenever the result can be interpolated;
  fragment code runs per pixel.
- Runtime toggles are uniforms. A compile-time macro toggle creates a
  new shader permutation and a first-use compile hitch.
- Time enters through a speed-scaled uniform, so pause, slow motion,
  and deterministic capture can control it; a raw clock read cannot
  be frozen by the frozen-spec discipline.
- Colour uniforms are declared in source colour space; an unmarked
  colour is read as linear math and washes out.
- Normalise direction vectors before reflection/lighting math.

## Review checklist

- [ ] Dissolves cut (scissor/hash), not blended, unless sorting is the
      stated reason.
- [ ] Per-entity variation carried per-instance; materials shared.
- [ ] Vertex-stage placement justified for every displacement.
- [ ] No macro toggles, no exact float equality, no raw clock reads.
- [ ] Depth reconstruction names its depth convention.

## Guardrails

- Preconditions: the effect is named first (dissolve, hit-flash, triplanar, wind sway, or a screen-space effect) and the target project surface (WGSL or GLSL) is stated before any recipe is applied.
- Forbidden: copying source shader code from a studied project (mechanisms only, re-expressed for project surfaces); a blended dissolve where a cut is required; duplicating a material per entity to vary a flash; a compile-time macro toggle or a raw clock read.
- Stop conditions: a recipe cannot be stated with its cost rule (vertex-versus-fragment placement, depth convention, colour space) - the effect stops at that recipe with the missing term named.
- user-escalation acts: none by default; finished-class verdicts on a rendered effect belong to the user's eye.

## Outputs

- Artefacts: the effect recipe in project WGSL/GLSL form - its mechanism, per-instance or uniform carriers, stage placement, and the cost rules it was checked against.
- Homes: artefacts land in the title or engine tree the job names, beside the shader surface they target.
- Formats: shader source for the named project surface, with time, colour, and interaction values carried as declared uniforms.
- Verification: the review checklist runs on the recipe - dissolves cut not blended, per-entity variation per-instance, no macro toggles, no exact float equality, depth convention named for screen-space work.
- Failure output: the checklist item that failed named - never an effect passed on a visual impression alone.
