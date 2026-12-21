---
name: ai-mcp-mcp-skill-over-mcp-async-drive-lumen-sprite-to-3d
description: >-
  Drive lumen's parametric 2D-sprite-to-3D character factory, the
  production route: identity lock against the keeper-governed foundry spec,
  build_character.py ( builder) authoring skeleton, weights and the
  Fac_ panel from the spec, panel completion by panel algebra, R-6 springs
  derive+probe, and the A10.1/A10.2 gates, exporting glTF/GLB-first.
  Trigger when the user asks to build a character from a foundry spec, run the
  parametric factory or collection rig builds, complete a Fac_ panel, derive
  springs, or export a built character to an engine.
---


# Lumen Sprite-to-3D

Turn a 2D sprite into a high-quality, editable 3D character — not a static
mesh dump. The factory keeps the 2D art as the design authority (identity
lock), builds every character parametrically from her foundry spec, and
exports one canonical model through thin per-engine adapters.

> **Status 2026-12-01: PRODUCTION ROUTE.** The parametric factory is the
> standing production route and has built and gate-passed collection bodies:
> second-cast batches 1 and 2 (Cordelia, Kaisa, Katya, Manon; Sadie,
> Valentina, Vivienne, Yuna, Zuzana) plus Alma's produced artefact on the
> parametric/one-import route
> (`records/`,
> `RIGS-BATCH2-RECORD.md`, `PRINCIPALS-RECORD.md` §2.5 — census, bend
> battery, panel and springs gates PASS).
>
> **Correction, 2026-12-01 (rule 13):** the previous status block —
> ~~"Status 2026-10-03: architecture phase … No 3D MCP tools have shipped
> yet — do not claim sprite→3D conversion works end to end"~~ — was FALSE
> by the date of this correction and is struck. The parametric builds
> cited above supersede it. Two further claims from that era are likewise
> superseded, in place, below: the "Mixamo-compatible skeleton" as the
> canonical-base description, and the "10 canonical portrait emotions" as
> the face surface.

> **Terminology:** platform terms follow the project register at
> `records/` () —
> project-neutral text uses the glTF terms (morph targets, skin, node).

## Locked decisions (the user's calls — do not relitigate)

- **Parametric factory**, not single-view neural reconstruction.
- **Mature set is the default target.** Canonical base and identity pipeline
  are built for the mature companions first; base set is a later variant.
- **glTF/GLB is the canonical interchange.** Blender, Unity, Unreal, and
  Godot all import it natively. One rigged model + thin adapters — never N
  independently generated models.
- **Canonical armature by construction** (supersedes "Mixamo-compatible
  skeleton", struck 2026-12-01). The builder authors the skeleton from the
  spec in the same pass as weights and panel; there is no separate
  skeleton-fitting or retarget-compatibility promise. Bone names on the
  second-cast builds are `mixamorig:`-prefixed and those artefacts census
  at 54 joints (RIGS-BATCH1/2); Alma's produced artefact carries 162 bones
  and 339 morph targets (PRINCIPALS-RECORD.md §2.5). Counts are
  per-artefact census facts, never a universal constant — census the
  artefact in front of you.
- **The face surface is the `Fac_` panel, completed by panel algebra**
  (supersedes the "10 canonical portrait emotions" expression set, struck
  2026-12-01). The base panel  carries 56 `Fac_` keys
  (`records/` §1). The parametric builder
  authors 36 `Fac_` targets per girl from her spec's morphs list
  (RIGS-BATCH2 hand-off); the 21 base-only keys a build lacks are
  constructed from the girl's OWN stored deltas by the panel algebra —
  sparse measured relations, never vertex data transported from the base
  or another girl (panel-completion-cure §§1–2). After completion the
  second-cast body meshes census 57 `Fac_` targets (36 built + 21
  constructed; RIGS-BATCH1), and Alma's artefact passes panelbar 56/56
  keys (PRINCIPALS-RECORD.md §2.5). The 2D portrait-emotion templates
  remain 2D recipe material; they are not the 3D face surface.
- First working export gate: **Blender** (free, scriptable, where models get
  finished). Then Unity, Unreal, Godot. VRM, FBX, and USD/USDZ adapters after
  the glTF path is proven.

## The production pipeline

The chain , as run for every girl in RIGS-BATCH1/2 and (in its
one-import form) for Alma in PRINCIPALS-RECORD.md §2:

1. **Identity lock.** The keeper portrait governs the character's
   characteristics in her spec ; pin measurements are artefact
   evidence, and a portrait/pin conflict is reported with the portrait
   governing. The 2D art is the design authority; every later stage
   validates against the locked record.
2. **Foundry spec.** The build consumes the girl's keeper-admitted foundry
   spec, hash-verified against the minting record before the build
   (RIGS-BATCH1 step 1; RIGS-BATCH2 canon-pin table — every spec sha256
   verified in-pass before building). A spec  is not a mesh
   artefact: census the artefact class the task consumes before dispatch
   (ledger L-159, second entry).
3. **Parametric build — `build_character.py` (the  builder).**
   Invocation : the builder is a Blender `--python`
   script, not a CLI — `blender --python build_character.py --
   <workdir> <spec.json>` under the official Blender 5.3.0
   build, with `argv[0]` = workdir and `argv[1]` = the spec
   JSON path inside it (`z_scale` / `radial_scale` default
   1.0). The per-girl stage driver is `run_girl.sh <girl>
   <BodyObjName>` (build → expect → census → battery →
   controls → springs → probe). **Repo home — landed
   2026-12-19 (supersedes the "no versioned repo home yet /
   user item T7" line, struck in this refresh):** the
   builder now lives in the **foundry kit**, `tools/foundry/`
   in both engine trees, on branch
   `main` — lumen @ `0cb3ac8` @ `d74cab37`, pushed on both remotes, **not yet on
   either main** (landing to the mains is the user's act).
   The kit's `build_character.py` is byte-identical to the
   batch-1 builder  (sha256 `b50faeb2…`, verified
   from both branches). **The batch-2 builder is LOST:**
   batch 2 ran `70d2e685…` from a task seat removed at pass
   close, and the exact byte stream was not found on either
   machine (the the authoring machine copy since changed to `250fbef5…`) —
   stated plainly in the Phase 1 census
   (`~/app`
   §3) and the foundry README. Any future batch-2-equivalence
   claim must be re-gated on the surviving batch-1 builder,
   never inherited from the lost one. Note this builder is
   **not** the lumen repo's `lumen-factory` crate — that
   crate's headline contract is a **code-first character
   factory** (one identity record + `lumen.factory-params`
   v1 → canonical skeleton, procedural base mesh,
   byte-identical GLB; PHASE1-CENSUS §1), with the
   conversion bins (`gltf_ingest`, `gltf_rig`, `pmx_census`,
   `pmx_convert`) as attached tooling. It does not consume
   foundry specs and does not run this Blender route. The builder authors skeleton, skin weights and the morph panel from the
   spec in one pass. There is no source mesh, no skeleton fit and no
   Data Transfer step in this chain, so the L-157 transfer failure modes
   cannot occur (L-159). The builder's own gate (`gate_fleet.py`) plus
   the build-record census close this stage. Blender is the official
   5.3.0 build throughout (RIGS-BATCH1/2).
   **Part/assembly record.** The build is one pass, but it is not a
   monolith for the record: the build record decomposes the result
   into its named parts — skeleton regions, face panel, hair,
   garment shells, props — each with the joint or seam that owns
   it and its palette/material anchors, beside the assembled-whole
   census. Parts are what later tasks repair, re-dress, and
   re-animate; a build whose record cannot name its parts has no
   maintenance surface, however clean its whole-figure census.
4. **Panel completion.** Dump the girl's body deltas, construct the
   missing base-only `Fac_` keys from her own deltas by the panel
   algebra (construction table and coefficients :
   panel-completion-cure §2), append in the blend, and verify with the
   cure's gates (GLB identity + formula). The girl-side algebra
   preconditions are read from a construction probe before any key is
   trusted (RIGS-BATCH1 step 3: MidUp uniform slide, std 0.000).
5. **Springs derive + probe (R-6).** The softbody payload is derived by
   key from the defaults table (v1.1.0  in the collection tasks) per
   the spec's `physics.spring_profile_ref` — never copied values — and
   probed in the project harness (the engine-rig SoftbodySim), with the C1
   parser-refusal and C2 drag-zero controls built in. Bindings a spec
   leaves unbound stay UNBOUND and named: for NO-EVIDENCE girls in
   batch 1, bust and hair springs were unbound by the specs' own
   language, resolving only when a cup is evidenced via the cure-A
   authored-ring measurement on the admitted build (RIGS-BATCH1,
   §Springs binding). On the principals, eight payloads were derived
   and probed with controls TRIPPED on all eight and 48/48 regions in
   band (PRINCIPALS-RECORD.md §3).
   **Named-profile route (Physics Atelier, 2026-12-19).** The
   foundry kit gains a named-profile derivation on branch
   `main` @ `38602ba` (stacked
   on the foundry branch, pushed, not in main): a spec binds
   regions by reference —
   `physics.spring_profile_ref.named_profiles` entries of the
   form `atelier:<preset>/<feel>` — and
   `tools/foundry/derive_springs.py` resolves each name
   against `tools/foundry/spring_profiles.json`
   (`foundry-spring-profiles/1`: per-part presets × the four
   feel tiers soft / very_soft / standard / firm), derived by
   reference, never copied into the spec — the R-6 rule above
   in named form. `tools/foundry/probe_springs.py` carries
   the fixtures, refusal controls (unknown preset/feel,
   malformed ref, undeclared region) and the determinism
   check.
6. **A10 gates.** The fit-pass gates are the verification surface for a
   build that carries its rig by construction (L-159):
   - **A10.2 export census** — blend census (joints, per-mesh morphs,
     weight coverage: 0 zero-weight, 0 over-4 required) must agree with
     the GLB census. The GLB side includes the sparse-aware morph census
     (`morph_census.py`, beside the PI-LMD adapter, importing its cured
     accessor model): per-target decoded value ranges filed in the build
     record before pin admission — a names-only GLB census does not
     satisfy this gate (standing gate, user ruling W10 2026-12-07;
     record `records/`).
     FLAT_TARGET and DECLARED_DECODED_MISMATCH are named findings —
     evidence for the verdict, never an automatic FAIL. Planted controls are part of the gate: 50 planted
     zeroed verts detected exactly, a planted bone rename detected by
     name (RIGS-BATCH1 step 5). A GLB zero-weight count alone never
     carries this verdict — the exporter hides unskinned verts behind
     a `neutral_bone` (L-160; Alma's plant grew the GLB skin 162 → 163
     joints while its weight sums read clean, PRINCIPALS §2.5).
   - **A10.1 bend battery** — rotation-from-rest convention, 5 poses
     (elbow, knee, hip, shoulder, spine) + weight leak; PASS 5/5 per
     girl in both batches, and 5/5 on Alma's artefact with 0.0°
     read-back error (PRINCIPALS §2.5).
   - **Pin admission** — the panel-completed blend + GLB hashes are the
     girl's pin ; the raw build artefacts are retained beside
     them (RIGS-BATCH1 step 4).
7. **Export adapters.** glTF/GLB first, then VRM, FBX, USD. Gate: the
   exported file imports into the real target (Blender first) with rig,
   morph targets, and materials intact — **never claim engine compatibility
   until exercised in the actual tool.**

Alma's variant (PRINCIPALS-RECORD.md §2.1): where no fittable likeness
mesh exists, the body is built on the parametric/one-import route driven
from the foundry spec, with any independent model (her `alma-base.glb`)
used as **measurement evidence only, never as a registration target**;
the assembly carries the canonical armature by construction and the same
gate stack runs as the verification surface.

## 2026-12-19 surfaces (branch state, verified 2026-12-19)

Landed in lumen today; **none is on lumen main and none is
in the /opt install** — all are pushed branch work in the
the workstation mirror, based on main `18b74dd`. Landing to main is
the user's act. the engine carries its own equivalent of each
under the engine separation doctrine.

- **Foundry kit** — `tools/foundry/` on branch
  `main` @ `0cb3ac8` (the engine twin
  @ `d74cab37`): the  builder (`build_character.py`,
  byte-identical to batch-1 `b50faeb2…`),
  `proportion-template-female.json` /
  `proportion-template-male.json` (`proportion-template/1`),
  `build_template.py`, `template_to_spec.py` (template +
  `foundry-delta/1` → foundry spec, byte-identical output),
  `measure_factory.py` (the 27-landmark instrument),
  `gate.py` (the factory-route gate), `foundry_build.py`
  (the hand driver), reference deltas and
  `reference/prima_spec.json`. The kit README states the
  template gate  as **27/27 landmarks, both sexes**
  — that figure rests on the Stylised Base Mesh adaptation
  record (ADAPT 2026-12-19); `gate.py` was **not** re-run in
  this refresh, so cite 27/27 as the branch's claim, not a
  re-measured gate.
- **Physics Atelier** — branch
  `main` @ `38602ba`: the R-6
  named spring profiles inside the kit (see pipeline step 5).
- **Avatar-transfer adapter** — branch
  `main` @ `c712718`:
  `crates/lumen-avatar-transfer` — in-tree avatar-to-avatar
  transfer for factory GLB/VRM avatars (own Cargo.toml/lock,
  gate test). the engine main already carries its own
  `~/app`.
- **Sprite-motion fold** — branch
  `main` @ `e54faa5`:
  in-tree `crates/sprite-motion-core` +
  `crates/lumen-sprite-motion` — lumen's own fold of the
  sprite-motion mechanisms. (Pushed — live `git ls-remote`
  2026-12-19 supersedes the L04 grill's "no remote
  counterpart" line.)
- **DFEC lumen equivalent** — branch
  `main` @ `e99cfc9`: the
  DFEC mechanisms in `crates/lumen-facestate`, the lumen
  counterpart to this factory's `Fac_` face surface —
  detail in the sfw-pipes skill's surfaces section.

## Conforming intake gate — the Wrap contract (Night School Plan 38)

Adopted 2026-11-08 (per ) from Plan 38's gated Wrap3D study
(TECHNIQUE W-1…W-10; both rebuilds priced the skipped-precondition
failures). Any conforming/wrap step feeding this pipeline — factory
conversions and headhack conforming alike — passes this gate form
at intake. Note: the parametric production route above contains no
wrap/transfer step; this contract binds the tasks that still conform
donor or likeness geometry into the pipeline.

- **W-1 Interchange contract (named).** Both meshes cross the tool
  boundary under explicit switches: modifiers applied, vertex order
  kept, normals + UVs + material groups written, one scale/axis
  convention. Unnamed switches silently rebind point indices.
- **W-2 Pre-alignment verified numerically.** Template and target
  are aligned in scale and pose BEFORE the wrap tool, against the
  canonical frame — measured, not eyeballed; the wrap applies
  identity transforms only. (Priced: a 10 % scale miss costs
  45–51 mm at the bust anchors.)
  **Amendment A — RATIFIED 2026-11-29.** The prior operational reading of this rule —
  ~~bounds-min translation + uniform height scale for every
  donor~~ — is superseded for part-separated donors, in place,
  from that date. W-2 now names two registration methods:
  (i) **bounds-min** — bounds-min translation + uniform height
  scale — remains the rule for **unseparated** donors;
  (ii) **body-composition** (record name `body-composition/1`) —
  for a donor that has passed part separation with a recorded
  body part: uniform scale from the two figures' heights; ground
  seating from each figure's own ground plane; x/z translation
  from the median, over joint-derived bands, of (destination
  band centre − scaled donor band centre), band centres read by
  one identical front-anchored window instrument on both
  figures. A donor whose core bands cannot be read is refused
  by name and is never bounds-aligned as a fallback. The
  registration (method, scale, translation, band table,
  per-region residuals) is recorded in the run manifest.
  Evidence: Phase 4 of the the engine-meshfit build
  (`records/`) —
  C3 donor side IoU 0.566 → 0.862 under body-composition
  registration; synthetic merged-figure control mis-seated
  0.114 H under bounds-min, < 0.01 H under body-composition.
- **W-3 Named sets only.** Subsets are defined from NAMED sets
  (project form: vertex groups + the standard's anchor sets), never
  from ad-hoc selections — hand-lassoed subsets differ between
  runs and operators.
- **W-5 Correspondence carries its geometry hash.** Every
  correspondence/anchor set records the hash of the geometry it
  was derived from; a mismatch refuses. A set authored against
  other geometry is cleared, never reused. (Priced: a stale state
  passes at global mean 0.46 mm while its bust anchors sit
  15–18 mm off — the E4 signature.)
- **W-8 Correction layer.** The raw conform is never edited: Basis
  = machine result, a named Correction shape key carries all hand
  work. This is what makes a conform auditable.
- **W-9 Texture pass separate.** Texture transfer runs in UV space
  AFTER geometry settles; the template's UVs exist and are sane
  before that pass (a texture-pass precondition, not a wrap one).
- **W-10 Blend, don't swap.** Results land as shape keys/blends on
  the canonical body, never as mesh swaps — rig, weights, and the
  host's other morphs survive.

CONDITIONAL forms: **W-4 exclusion subsets** — when a source bears
cavities (eyeball parts, teeth, mouth interior, eye moisture),
subsets on BOTH sides exclude the no-correspondence anatomy BEFORE
solving, or the solver drags surface verts into the cavities.
**W-7 multi-resolution solve** — for large-displacement
conversions: global fit first (rigid + ICP-analog), then a
subdivided local projection, then a bound refine. A single raw
nearest-surface projection is REJECTED as a pipeline (it folds at
concavities and bridges lips/eyes). Correspondence placement is
feature-ordered at density matched to feature complexity (W-6) —
the authoring order for any future denser anchor sets.

## Working the repo

- Repo: `~/lumen` on the workstation (remote `qompassai/lumen`).
  (The old `~/sprite-mcp` path no longer exists — verified 2026-10-12.)
  Sandbox clones are stale; the workstation is the source of truth.
- All cargo work runs on the workstation, rootless as , via
  `~/bin/the workstation-ssh` — never plain `ssh the workstation`.
- Rust code follows `tiger-style-rust`. Tests split ~50/50
  validation/adversarial. Threat-model model inputs, generated scripts,
  native plugins, and asset parsing.
- Commits: inspect status/diff, stage only intended files,
  `git diff --cached --stat`, run the real gates (build, tests, clippy),
  push without force, verify the remote commit. One-time push authorizations
  only — never assume a standing auth.

## Operating rules

1. Trial on ONE companion for a new build variant; show the
   comparison phone-readable; collection only on the user's word.
2. Never present neural-reconstruction output as factory output — different
   route, different quality bar, not what was decided.
3. Format requirements come from primary sources (Khronos, VRM Consortium,
   Autodesk, OpenUSD, official engine docs) — see
   `~/lumen-2d3d/format-research.md`. Mark anything unverified.
4. Curative fixes, not documented limitations. If an export fails in the
   real engine, fix the exporter.
5. Every gate ships its positive control in the same session (planted
   zero-weights, planted bone rename, springs C1/C2). A clean result
   without its control is UNVERIFIED, not PASS.
6. **Reload-the-artefact rule (FR-06, 2026-12-19).** Any pixel /
   coverage / content check of a rendered or exported artefact must
   reload the written file from disk and compute its stats from the
   reloaded bytes only — never from the producing run's in-memory
   buffers — and report PASS / BLANK / FAIL against stated
   expectations, with a deliberately-blank artefact as a control.
   Verification / solo passes write only to part-specific filenames,
   never to the composite's output paths (FR-07).
## Available connectors

Use `muse.connector_search` to find the current connector docs before following
recovered instructions.
