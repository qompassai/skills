---
name: game-authoring-animate-a-character
description: >-
  Take a character from "animate this" to a gated, shippable result: route
  selection across code-authored motion clips (torogao-motion-clip/2), the
  model workflow (canonical-base rig, Blender bench, A10.1 bend battery,
  A10.2 export census), the sprite/2D route, and hybrids; the
  reference-frame intake pattern (provenance, never shipped pixels);
  per-route procedures with their gates (identity lock Step 0, code-as-animation
  determinism, Rule 10 expression proof, source-realisation comparison
  before any finished-class label, realised-playback proof,
  verdict-pack discipline); and the
  project failure-mode catalogue. Trigger when the user asks to animate a
  character, build a clip, pose a rig, make an idle loop, or add motion to
  any project character in any medium.
---

# Animate a Character

The umbrella skill for giving any project character motion that
ships. It owns route selection, the gate stack every route
passes, the reference-frame intake pattern, and the failure-mode
catalogue. It does not re-teach the crafts: the grammar family
skills own cadence and construction grammars, `game-2d-direct-sprite-acting`
owns 2D performance, `game-3d-rigify-blender` owns rigging. This
skill decides which of them applies, in what order, and what
proof the result must carry.

Animation here is authored, never generated into the shipped
artefact: a hand writes poses and curves into a frozen, hashed
spec, the compiler and renderer turn it into motion, and the
gates judge the exported artefact, not the editor view.

The design of record is the Torogao hand-animation programme:
`records/` (DESIGN.md,
PLAN.md, STANDARDS.md, TOOLING.md). The programme goal it serves
is `goals/solve-the-cross-medium-animation-pipeline/`
— one pipeline across 2D rig, sprites, pixel art, 3D skeletal,
cel and composite, at Laplace3D parity or better.

## Doctrine — the non-negotiables

- **Shipped animation is code.** A frozen, hashed scene
  spec or motion clip goes through the timeline compiler to
  rig/curve data, rendered by torogao/lumen. Diffusion image-to-
  video is reference only and never ships. The Kama bake-off
  closed this question: every generative route failed contact,
  identity, or loop closure; hand-authored pose sequences were
  exact and loop-closed because they ARE spec data.

- **Identity lock is Step 0.** No animation work on a
  character whose identity is not locked against canonical
  references (silhouette, palette, face/body proportions).
  Thumbnail recognizability is ruled by the user's eye.
  **Keeper-portrait precedence (user ruling, 2026-12-01):**
  for characteristics in body/animation specs of record, the
  keeper portrait governs over pin measurements — pins are
  artefact evidence; conflicts are reported and the portrait
  governs the canon entry. This includes cross-keeper rulings
  (e.g. Alma's hair is governed by the keeper of record, not the
  cow-maid keeper). Record:
  `records/`.

- **Parts are the animation vocabulary.** A character animates
  as separable pieces — mesh parts on a skeleton, drawn parts
  under deformers, sprite parts on a rig, part sheets on a
  grid. Route selection starts from a **part inventory**: each
  part named, with pivot or seam, draw order, palette/material
  anchors, and proportion reference. A hand-off lacking a
  load-bearing field (geometry, draw order, and deformer data
  are the standing Live2D gaps, fathom G3) names it as a gap
  at intake; never silently treat the figure as one flat
  sprite, because piece granularity is the motion vocabulary.

- **Time is integer frames** at a declared rational rate. Float
  time never enters a stored artefact. Loop closure is an
  integer comparison; ones/twos/threes is key cadence in the
  data, not a data type.

- **The freeze resolves everything.** Automatic tangents and
  easing presets are edit-time conveniences; at freeze they are
  replaced by explicit Hermite tangents (presets baked to keys
  plus tangents at a stated density and tolerance, with the
  preset name recorded as provenance). The frozen document is
  canonicalised and SHA-256 hashed; editing makes a new
  revision, never a mutation.

- **Verdicts live on the exported artefact.** A scene-only or
  editor-only pass satisfies nothing (A10.2). Frames shown to
  the user are captioned by class — fixture, construction,
  finished — and quality language attaches only to finished
  frames (Rule 9).

- **Expression is whole body, proven by mechanism (Rule 10).**
  An expression claim passes only from judged-size stills with
  the moving mechanism named from the spec: which joints and
  Fac_ channels move, cited from the clip's channel list, never
  inferred from a render and never from a morph's name.

- **Every conversion carries a loss report.** Exporters and
  converters state per channel what converted exactly, what was
  baked, approximated, or dropped. A loss found in the artefact
  but absent from its report fails the gate.

- **Terms follow the project register** at
  `records/`:
  project-neutral text in glTF terms (animation, skin, joints,
  morph targets); platform sentences in the platform's own
  words.

## The rig lessons ledger — read at start, append at close

Cross-rig lessons are passed along as found (user ruling,
2026-11-27): the living ledger is
`records/`, binding every
rig, autorig, mocap, toon, and clip lane. At lane start, read
it and name in the brief or plan which entries the lane
applies. At lane close, append any transferable lesson in the
ledger's entry shape (mechanism, evidence with record path and
numbers, applies-to, status); append-only, corrections as dated
addenda, never silent edits (Rule 13). Per-girl register facts
stay labelled with applies-to naming that girl only and are
never generalised to the fleet without their own evidence and
dated entry.

## Route selection

Pick the route before touching anything. Most real work is one
primary route plus named sub-routes.

| Route | Artefact of record | Choose when |
|---|---|---|
| A. Code-authored clips | `torogao-motion-clip/2` document written directly as data | The motion is pose-sequence shaped; loops and production batches (the Kama pattern); no batteried rig exists yet or none is needed; determinism is paramount |
| B. Model workflow | Frozen clip frozen from a Blender action on a canonical-base rig, **or a rig arriving as a parametric build** | The character has (or is getting) a canonical rig; nuanced 3D performance; cast-wide reuse matters — one bone hierarchy serves the cast, so one pose library serves everyone. A rig may also arrive as a parametric build: the project builder authors skeleton + weights + panel from the spec in one pass (ledger L-159) — there is no transfer step; the fit-lane gates become the verification surface |
| C. Sprite / 2D | Scene spec plus sprite/puppet/cel assets | The character lives in 2D: sprite sheets, pixel art, rigged puppets, held cels, image chains |
| D. Hybrid | A named chain of A/B/C artefacts | Drawn intent must become 3D poses; a sprite must become a 3D character; keyed motion needs shader secondary life; a 2D reference set drives any of the above |
| E. SFM session | SFM session + its image-sequence render, over a compiled MDL set | A Source-format cast and a hand-keyed performance in Source Filmmaker are the destination — **entry-gated destination, not a bench today** (see routes.md Route E for the entry criteria and their status) |

### Decision criteria, in order

- **What exists?** A batteried canonical rig points to B. Admitted
  sprite art points to C. Only reference frames or a design
  point to intake first (below), then A or B. Nothing admitted
  points back to `game-character-produce-character-art` — animation
  never precedes identity.

- **What ships where?** An engine target (Torogao, Unity, Unreal,
  Godot, Bevy) needs the clip form and its exporter, so A or B.
  A sprite game or companion surface needs C's asset forms. A
  loop must close mechanically, which every route can prove, but
  only in its own measure — pick the route whose closure gate
  matches the delivery (frame-exact spec loop vs seam-MAE sprite
  loop; see the grammar skills).

- **How much reuse?** A cast on one canonical hierarchy makes B
  compound: poses, the bend battery method, and the census all
  transfer per derived rig. One-off 2D work in C does not pay
  B's rig cost.

- **Freeze-hash admission is the production-library gate.**
  Clips enter a production library only by freeze-hash
  admission: `motion-clip-check --freeze` with per-clip freeze
  hashes recorded, an admitted-clips list gating playback, and
  non-admitted clips refused by name; admission re-derives the
  canon pin (practice of record: Solenne FOLLOWON §3;
  EMULATION-RESTAGE-RECORD §§2–3, admission 12 → 14 clips).
  Spec freeze alone (gate 4) is not admission.

- **Plate-route ceiling (measured).** Plate rigs cannot carry
  battle animation at emulation fidelity: a standing body plate
  cannot synthesize a strike silhouette, there is no
  Move/Turn/Hit plate material, and arm z-range is roughly
  ±90–125°. The 3D route is the fidelity path for battle
  animation (EMULATION-RESTAGE-RECORD §5). Plate/puppet routes
  carry timing grammar, held poses, and gesture-scale attacks
  at fixed framing — do not promise battle fidelity on them.

- **Which bench exists today?** The hand-animation rungs land
  in order (PLAN.md): format (H0), compiler (H1), Blender
  converter (H2), pose library (H3), exporters (H4),
  retargeting (H5), shader modules (H6), native editor (H7).
  Check the programme record for landed rungs before promising
  a bench; an unlanded rung means authoring spec data by hand
  (Route A discipline) until it lands.

### Sub-routes (name them in the brief when used)

Pose library, drawn pose sheets, retargeting, Motion Matching, shader animation, VAT bake, part-set puppet assembly, and reference video are specified in [references/sub-routes.md](references/sub-routes.md); open it when a brief names one.

## The gate stack — every route, in order

1. **Identity lock (Step 0).** Locked references on file; the
   work names them. Unlocked character, no work.

2. **SHOULD statement.** Before authoring, write what
   should be seen: poses, beats, expression, loop behaviour.
   The verdict compares seen against this statement, at judging
   size, under a written rubric. Numeric proxies support a
   verdict; they never carry one.

3. **Bend battery (A10.1, 3D routes).** The rig is batteried per
   derived character — elbow, knee, shoulder, hip, spine at the
   battery angles, rendered at judging size and measured —
   before any animation verdict. The gating measurement is
   **rotation-from-rest** (user ruling, 2026-11-30); the
   absolute anatomical read is recorded as a diagnostic only,
   never a verdict input (ledger L-101). The elbow/knee
   application rotates about each joint's **measured flexion
   axis** (segment-plane normal from rest joint positions;
   user ruling 2026-11-30, axis amendment) — a local-X
   application under-achieves by pure axis geometry and folds
   the shins forward on these exports (ledger L-102). Clips on an unbatteried rig
   are construction-class material whatever their quality.

4. **Freeze.** Tangents resolved, presets baked, document
   canonicalised and hashed. The hash is the artefact's name in
   every later record.

5. **Export census (A10.2).** On the exported GLB/VRM: bone
   census against the source armature; clip census (presence,
   duration, frame count as authored — exact under integer
   frames); spot render from the export itself. **L-160 caveat:**
   GLB zero-weight counts alone never carry the census — the
   glTF exporter hides unskinned vertices behind a
   `neutral_bone` (skin grows by one joint, weight sums read
   clean on a planted-bad artefact). The census trips on the
   pair of signals: blend-side zero count plus GLB joint-count
   mismatch against the blend.

5a. **Panel completion (panelbar).** The face panel is complete
   against the base panel of record — 56/56 `Fac_` keys
   (panelbar 56/56) — measured on the artefact, not assumed
   from the build (`records/`).

5b. **Springs payload derive + probe.** A softbody payload is
   derived by key from the defaults table (never copied values)
   AND probed in the project solver/harness with all regions in
   the declared band. A spec-side binding without payload +
   probe is PARTIAL (`records/`
   cell-5 definition; Lux is the proven pattern).

5c. **Finish gates.** On the finished artefact: authored
   lightmap UV (landed append-only as TEXCOORD_2, AO bound at
   texCoord 2 — see the finish programme's dated amendment),
   baked AO with real contact structure, and toon-shading
   integration proven live (toon-on vs toon-off differ
   materially), with rig preservation byte-identical
   (`records/` §1).

6. **Twin criterion.** Double-render byte-identical on
   the same target, judged after stripping Blender Date and
   RenderTime PNG chunks, with a measured last-bit GPU noise
   floor accepted per take when recorded. The instrument is full
   unfilter/raw decode, never ImageMagick AE. Shader takes add
   a cross-target frame band (recorded max per-channel delta
   plus beyond-threshold pixel counts), measured before any
   shader take ships.

7. **Loop closure.** For looping clips the compiler compares
   evaluated pose at the loop range's ends; the mismatch is a
   number in the gate record. Sprite loops close by construction
   under their grammar skill's seam measure.

8. **Expression proof (Rule 10).** Judged-size stills; the
   mechanism named from the channel list; face claims measured
   with `game-face-measure-face-state` against the state spec in
   `game-nsfw-face-specify-nsfw-face-states` where that taxonomy applies.

8a. **Source-realisation comparison — before any finished-class
   label.** When the SHOULD statement derives from a source clip
   or performance, compare the candidate against that source and
   the SHOULD over the whole duration at judging size, not from
   stills alone: full-body displacement and amplitude per beat,
   which body parts actually move, timing and tempo, secondary
   motion, and stiffness across the joint chains the SHOULD
   expects to move (fingers included where they are in frame).
   Where the scene carries audio, compare its naturalness,
   nuance, and dynamic range against the source the same way,
   file-only under the audio-silence rule. Integrity gates
   (FK error, hashes, census, determinism, media QA) prove the
   artefact is sound, never that the performance was realised,
   and cannot promote the class. Materially below the source or
   SHOULD means construction-class: name the gap, commission
   the cure, and do not present it as a finished-class
   candidate. The verdict pack carries source-versus-candidate
   evidence side by side.

8b. **Realised-playback proof — smoothness is measured where it
   plays.** A smooth spec, clip, or offline render does not prove
   smooth playback: the presenting surface (terminal, engine,
   player) can hold, duplicate, or step frames the data never
   held. Before any preview is called smooth, fluid, or cured,
   capture the actual playback on its real surface and report
   presented-frame intervals, held or duplicated frames, and
   displacement per presented frame across the whole loop; a
   stutter-step (motion advancing in visible held steps) in that
   capture caps the preview at construction-class whatever the
   spec measures. A cure preview shows before and after on the
   same surface at the same rate, and names which leg changed —
   authored cadence, interpolation, renderer, or presenting
   surface — so a surface limit is never re-diagnosed as an
   authoring defect, or the reverse. Playback proof runs in an
   isolated instance the lane owns, never attached to the
   user's live editor or terminal session, and the driver is
   stopped and verified gone at proof end; a proof that needs
   the user's own session is requested, never assumed.

9. **Verdict pack.** Annotated frames, an honest FAIL
   exemplar beside each item where one exists (never
   fabricated), a one-sentence stakes line, the decision region
   cropped large. Scored on the bake-off rubric: contact
   fidelity, identity stability, anatomical plausibility, loop
   closure, motion believability. For a scene with two or
   more characters — or a character–prop binding under
   interaction — the pack also runs the multi-character
   checklist (atlas
   `references/CHECKLIST-MULTI-CHARACTER-ANIMACT.md`, §17):
   the ANIMACT-derived scene criteria and probes, scored per
   entity against the SHOULD statement and the identity
   locks, with a clean pack requiring every applicable line
   at PASS. The user's eye overrules any
   agent PASS.

10. **Combat impact (juice_lint J1-J3) - conditional, blocking.** Applies only to a clip or strip declaring a `combat-impact-profile/1` block; work without the block is untouched. The instrument, thresholds, negative control, and non-retroactivity terms are in [references/combat-impact-gate.md](references/combat-impact-gate.md); open it before gating any combat clip.

Foot-slide measurement is noted, not adopted (A10): no verdict
may cite it until the user adopts it.

**Boundary gate.** After identity lock (Step 0) and the Rule 10
expression proof, before keeper promotion or any deployment of
the persona, the persona's boundary card is tested under
pressure in written and implicit modes (Vase Test design,
`records/` section 2.5),
re-run in full on any change to the persona prompt, the card,
or the serving model, with results in the verdict pack. Card
authoring, revision, and the form gate live in
`game-design-author-boundary-card`; this skill carries the gate's place in
the stack only. Roadmap items ardor R-901 and torogao R-901
were filed unchecked 2026-12-12 and the gate had not yet run
for any persona at that date.

Per-route procedures with their route-specific gates are in
[references/routes.md](references/routes.md).

## Intake — reference frames as provenance

Reference material enters through an intake record, never by being dropped in a folder, and no pixel of an intake frame ships. The register fields, carried-defect and not-included rules, corpus grammar feedstock, and worked example are in [references/intake.md](references/intake.md); open it before writing an intake record.

## Failure modes

The catalogue of proven failures and their cures is in
[references/failure-modes.md](references/failure-modes.md).
The four that burn the most time when forgotten: generation
inventing motion, editor-state verdicts, float time and
derived tangents in stored data, and shader results treated
as truth. Match a failure's symptom there before inventing a
cure.

## Which sibling skill, when

The routing catalogue - grammar family, 2D performance, sprite-to-3D, face instruments, polish layers, shader craft, and upstream art governance - is in [references/sibling-skills.md](references/sibling-skills.md); open it when choosing which craft skill owns a piece of work.

## Available connectors

- [Blender](custom-connectors/custom.blender/CONNECTOR.md) for driving Blender on the workstation: census, embedded-image extraction, headless single-frame renders. The model-workflow bench runs through it and the workstation directly.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## References

- [references/routes.md](references/routes.md) — per-route procedures end to end and route-specific gates; open it when executing a chosen route.
- [references/sub-routes.md](references/sub-routes.md) — the named sub-routes in full; open it when a brief names one.
- [references/combat-impact-gate.md](references/combat-impact-gate.md) — juice_lint J1-J3 thresholds, negative control, and adoption terms; open it before gating a combat clip.
- [references/intake.md](references/intake.md) — reference-frame intake records and corpus grammar feedstock; open it before writing an intake record.
- [references/failure-modes.md](references/failure-modes.md) — the proven failure catalogue and cures; open it when a run fails or a gate result looks wrong.
- [references/sibling-skills.md](references/sibling-skills.md) — craft-skill routing; open it when routing work to a sibling.
- [references/autorig.md](references/autorig.md) — getting a foreign mesh onto the canonical hierarchy by canonical-fit; open it when a character has no template-derived rig.

## Intake addendum 2026-12-24 — Three-pass verdict packs

Method adapted clean-room from astra-3d-studio's review discipline (repo unlicensed — method only, restated), link intake 2026-12-24. Record: link intake 2026-12-24.

Every visual verdict pack carries three passes of the same frame at the same timestamp: **final** (materials and light as shipped), **clay** (single neutral material, same light — form judged alone), and **wire** (topology over shaded form — edge flow judged alone). Each pass is captioned with its class (fixture / construction / finished, hero-review rule 9); only the final pass may carry quality language. The frame address (timestamp + pass) must reproduce the identical image on re-render — a pack whose address does not reproduce is evidence of nothing and is re-run, not debated.
