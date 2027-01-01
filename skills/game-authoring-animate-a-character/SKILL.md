---
name: game-authoring-animate-a-character
description: >-
  Take a character from "animate this" to a gated result: route selection —
  code-authored motion clips (torogao-motion-clip/2), the model workflow
  (canonical-base rig, Blender bench, A10.1 bend battery, A10.2 export
  census), the sprite/2D route, hybrids; the reference-frame intake pattern
  (provenance, never shipped pixels); per-route procedures and gates (identity
  lock Step 0, D-1397 determinism, Rule 10 expression proof, source- and
  reference-anchored form-realisation comparisons before any finished-class or
  keeper label, a missing governing portrait or admitted reference capping a
  candidate at construction-class, presenter viewing the final still at
  judging size, realised-playback proof, verdict-pack discipline); and the
  failure-mode catalogue. Trigger when the Owner asks to animate a character,
  build a clip, pose a rig, make an idle loop, add motion to any estate
  character in any medium, or present a character candidate (still or clip)
  for a keeper, admission, or finished-class verdict.
compatibility: Requires the estate routes this skill selects between — the torogao-motion-clip/2 compiler for code-authored clips, and the official estate Blender build on primo at /opt/Blender/bin/blender (5.3.0) for the model workflow's bench and A10 gates; a route whose tooling is absent is reported, never simulated.
metadata:
  category: animation-motion
  domain: art-and-media
---

# Animate a Character

The umbrella skill for giving any estate character motion that
ships, and for presenting a character candidate — still or
clip — for a keeper, admission, or finished-class verdict. It
owns route selection, the gate stack every route passes, the
reference-frame intake pattern, and the failure-mode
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
`~/workspace/torogao-hand-animation-20261126/` (DESIGN.md,
PLAN.md, STANDARDS.md, TOOLING.md). The programme goal it serves
is `~/workspace/goals/solve-the-cross-medium-animation-pipeline/`
— one pipeline across 2D rig, sprites, pixel art, 3D skeletal,
cel and composite, at Laplace3D parity or better (D-196).

## Doctrine — the non-negotiables

- **Shipped animation is code (D-1397).** A frozen, hashed scene
  spec or motion clip goes through the timeline compiler to
  rig/curve data, rendered by torogao/lumen. Diffusion image-to-
  video is reference only and never ships. The Kama bake-off
  closed this question: every generative route failed contact,
  identity, or loop closure; hand-authored pose sequences were
  exact and loop-closed because they ARE spec data.

- **Identity lock is Step 0 (D-1410).** No animation work on a
  character whose identity is not locked against canonical
  references (silhouette, palette, face/body proportions).
  Thumbnail recognizability is ruled by the Owner's eye.
  **Keeper-portrait precedence (Owner ruling, 2026-12-01):**
  for characteristics in body/animation specs of record, the
  keeper portrait governs over pin measurements — pins are
  artefact evidence; conflicts are reported and the portrait
  governs the canon entry. This includes cross-keeper rulings
  (e.g. Alma's hair is governed by the D-064 keeper, not the
  cow-maid keeper). Record:
  `~/workspace/keeper-portrait-canon-20261201/RECORD.md`.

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
  the Owner are captioned by class — fixture, construction,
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

- **Terms follow the estate register (D-655)** at
  `~/workspace/engine-terminology-20261103/TERMINOLOGY.md`:
  estate-neutral text in glTF terms (animation, skin, joints,
  morph targets); platform sentences in the platform's own
  words.

## The rig lessons ledger — read at start, append at close

Cross-rig lessons are passed along as found (Owner ruling,
2026-11-27): the living ledger is
`~/workspace/rig-lessons-20261127/LESSONS.md`, binding every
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
| B. Model workflow | Frozen clip frozen from a Blender action on a canonical-base rig, **or a rig arriving as a parametric build** | The character has (or is getting) a canonical rig; nuanced 3D performance; cast-wide reuse matters — one bone hierarchy serves the cast, so one pose library serves everyone. A rig may also arrive as a parametric build: the estate builder authors skeleton + weights + panel from the spec in one pass (ledger L-159) — there is no transfer step; the fit-lane gates become the verification surface |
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

2. **SHOULD statement (D-221).** Before authoring, write what
   should be seen: poses, beats, expression, loop behaviour.
   The verdict compares seen against this statement, at judging
   size, under a written rubric. Numeric proxies support a
   verdict; they never carry one.

3. **Bend battery (A10.1, 3D routes).** The rig is batteried per
   derived character — elbow, knee, shoulder, hip, spine at the
   battery angles, rendered at judging size and measured —
   before any animation verdict. The gating measurement is
   **rotation-from-rest** (Owner ruling, 2026-11-30); the
   absolute anatomical read is recorded as a diagnostic only,
   never a verdict input (ledger L-101). The elbow/knee
   application rotates about each joint's **measured flexion
   axis** (segment-plane normal from rest joint positions;
   Owner ruling 2026-11-30, axis amendment) — a local-X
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
   from the build (`panel-completion-cure-20261201/RECORD.md`).

5b. **Springs payload derive + probe.** A softbody payload is
   derived by key from the defaults table (never copied values)
   AND probed in the estate solver/harness with all regions in
   the declared band. A spec-side binding without payload +
   probe is PARTIAL (`fleet-buildout-20261201/MATRIX.md`
   cell-5 definition; Lux is the proven pattern).

5c. **Finish gates.** On the finished artefact: authored
   lightmap UV (landed append-only as TEXCOORD_2, AO bound at
   texCoord 2 — see the finish programme's dated amendment),
   baked AO with real contact structure, and toon-shading
   integration proven live (toon-on vs toon-off differ
   materially), with rig preservation byte-identical
   (`finish-programme-20261201/PROGRAMME.md` §1).

6. **Twin criterion (D-1397).** Double-render byte-identical on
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
   Owner's live editor or terminal session, and the driver is
   stopped and verified gone at proof end; a proof that needs
   the Owner's own session is requested, never assumed.

8c. **Form-realisation comparison — before any keeper, admission,
   or finished-class presentation of a character candidate.**
   Gate 8a compares realised motion; this gate compares realised
   form, and it binds static stills exactly as it binds clips.
   Before a candidate is shown for a keeper or admission verdict,
   compare it at judging size, final and clay passes, against
   both its governing keeper portrait and the best admitted
   finished reference of the same class the estate holds (the
   canonical base's own stills, or the admitted reference models
   the Owner has named as the bar), at matched framing, scale,
   and light where the artefacts allow. Score the form axes the
   eye actually judges — hair mass and strand construction,
   face feature construction (eyes and lips authored as
   features, not discs and rings carried from a kit), neck and
   shoulder transition, bust and torso form, arm and hand
   anatomical form, silhouette — and record every axis that
   reads below the reference. A candidate's class is the lowest
   of its legs: geometry form, face and hair construction, and
   surface finish. A finished surface over a kit shell, a
   subdivision pass that multiplies tessellation of the same
   loft profiles, and measured ratios (vertex counts, component
   counts, sternum or neck measurements, panel, bend, and census
   numbers) each prove only their own property; none of them
   creates sculpted form, and none promotes the class. Density
   is not sculpt, and finish is not form. Any named reservation
   or below-reference item already in the lane's own record —
   plain arms, smooth straight hair, a loft-built head, carried
   kit features — caps the candidate at construction-class: the
   presenter never upgrades the headline above the lane's own
   determination, and a capped candidate is not presented for a
   keeper verdict at all. Its visual stays in the record; the
   Owner gets the gap census against the reference and the
   decision that actually exists — cure, or scrap the
   construction base and rebuild by the elegant route when the
   base form itself is the cause, rather than another measured
   cure iteration on the same shapes. Fixture and mechanism
   proofs follow the same rule: report the mechanism numbers,
   scope the decision to the mechanism, and do not show the
   construction visual for evaluation; the first artefact that
   can face a keeper question is built at production geometry.
   The one exception is the Owner explicitly asking to see it —
   then it is captioned fixture or construction up front, with
   no keeper or finished-class question attached. After a
   not-keeper verdict, the bar is re-derived from the Owner's
   critique plus a gap census against the named reference
   before anything is rebuilt; a cure scoped only to the
   candidate's own measurements repeats this failure.
   The comparison needs both its anchors to exist. A candidate
   missing its governing portrait or the admitted finished
   reference of its class cannot run this gate, so it is capped at
   construction-class and is not presented for a keeper
   verdict, however clean its surface censuses are. Identity
   invented procedurally — cage parameters, a stroke script, a
   text spec with no portrait behind it — is construction
   class by construction for a 3D head or character: the
   keeper route is reference-first, a portrait as the identity
   and proportion source, the head fitted to it with measured
   landmarks, and face features present as geometry or relief
   rather than paint alone. Where the fit machinery cannot
   carry the head, building that capability is the work;
   falling back to a procedural identity is not. Disclosing a
   reservation in the presentation does not cure it: a known
   fold, crease, or wrong judged size named in the same
   message that shows the still still caps the candidate, and
   the still is withheld. Finally, the presenter looks before
   presenting: whoever sends a candidate for a verdict views
   the final still or clip themselves at judging size, beside
   the reference, and records a plain read of whether it
   reads as the face or person it claims to be and what falls
   below the reference. A lane's gate numbers are never the
   headline of a presentation whose form comparison is
   unrecorded, and a presenter who has not looked does not
   present.

9. **Verdict pack (D-629).** Annotated frames, an honest FAIL
   exemplar beside each item where one exists (never
   fabricated), a one-sentence stakes line, the decision region
   cropped large. Scored on the bake-off rubric: contact
   fidelity, identity stability, anatomical plausibility, loop
   closure, motion believability. The pack carries the gate 8c
   form comparison and the presenter's own judged-size read.
   For a scene with two or
   more characters — or a character–prop binding under
   interaction — the pack also runs the multi-character
   checklist (atlas
   CHECKLIST-MULTI-CHARACTER-ANIMACT.md in the
   `game-motion-extract-grammar-atlas` skill's references, §17):
   the ANIMACT-derived scene criteria and probes, scored per
   entity against the SHOULD statement and the identity
   locks, with a clean pack requiring every applicable line
   at PASS. The Owner's eye overrules any
   agent PASS.

10. **Combat impact (juice_lint J1-J3) - conditional, blocking.** Applies only to a clip or strip declaring a `combat-impact-profile/1` block; work without the block is untouched. The instrument, thresholds, negative control, and non-retroactivity terms are in [references/combat-impact-gate.md](references/combat-impact-gate.md); open it before gating any combat clip.

Foot-slide measurement is noted, not adopted (A10): no verdict
may cite it until the Owner adopts it.

**Boundary gate.** After identity lock (Step 0) and the Rule 10
expression proof, before keeper promotion or any deployment of
the persona, the persona's boundary card is tested under
pressure in written and implicit modes (Vase Test design,
`~/workspace/vase-test-design-20261212/DESIGN.md` section 2.5),
re-run in full on any change to the persona prompt, the card,
or the serving model, with results in the verdict pack. Card
authoring, revision, and the form gate live in
`game-design-author-boundary-card`; this skill carries the gate's place in
the stack only. Roadmap items ardor R-901 and torogao R-901
were filed unchecked 2026-12-12; check their current state
before relying on the gate having run for a persona.

Per-route procedures with their route-specific gates are in
[references/routes.md](references/routes.md).

## Intake — reference frames as provenance

Reference material enters through an intake record, never by being dropped in a folder, and no pixel of an intake frame ships (D-1397). The register fields, carried-defect and not-included rules, corpus grammar feedstock, and worked example are in [references/intake.md](references/intake.md); open it before writing an intake record.

## Failure modes

The catalogue of proven failures and their cures is in
[references/failure-modes.md](references/failure-modes.md).
The six that burn the most time when forgotten: generation
inventing motion, editor-state verdicts, float time and
derived tangents in stored data, shader results treated
as truth, finish or density read as form, and presenting
without a reference anchor or the presenter's own look. Match a failure's symptom there before inventing a
cure.

## Which sibling skill, when

The routing catalogue - grammar family, 2D performance, sprite-to-3D, face instruments, polish layers, shader craft, and upstream art governance - is in [references/sibling-skills.md](references/sibling-skills.md); open it when choosing which craft skill owns a piece of work.

## Three-pass verdict packs

Method adapted clean-room from astra-3d-studio's review discipline (repo unlicensed — method only, restated), link intake 2026-12-24. Record: hatch `~/workspace/link-intake-20261224/RECORD.md`.

Every visual verdict pack carries three passes of the same frame at the same timestamp: **final** (materials and light as shipped), **clay** (single neutral material, same light — form judged alone), and **wire** (topology over shaded form — edge flow judged alone). Each pass is captioned with its class (fixture / construction / finished, hero-review rule 9); only the final pass may carry quality language. The frame address (timestamp + pass) must reproduce the identical image on re-render — a pack whose address does not reproduce is evidence of nothing and is re-run, not debated.

## Available connectors

- [Blender](~/workspace/custom-connectors/custom.blender/CONNECTOR.md) for driving Blender on primo: census, embedded-image extraction, headless single-frame renders. The model-workflow bench runs through it and primo directly.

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
- [references/touch-map.md](references/touch-map.md) — the MCP tools, binaries, and estate paths this skill touches; open it before dispatching a lane that must stage them.
- [evals/evals.json](evals/evals.json) — the eval cases for this skill, starter files under `evals/files/`; open it when grading or extending the skill.

## Guardrails

- Preconditions: the route is selected and named first, identity is locked at Step 0, and the governing portrait or admitted reference for the character exists before any finished-class claim is prepared.
- Forbidden: presenting a candidate for a keeper verdict on gate numbers alone; using shipped pixels from reference frames (intake is provenance, never shipped pixels); capping-free claims — a missing governing portrait or admitted reference caps a candidate at construction-class; authoring motion by generation into the shipped artefact.
- Stop conditions: any gate in the stack fails — the run stops at that gate with the failure mode named from the catalogue; the multi-character checklist (in the grammar-atlas skill) must pass per entity for multi-character packs.
- Owner-escalation acts: the keeper, admission and finished-class verdicts are the Owner's eye; this skill prepares the verdict pack and never pre-decides it.

## Outputs

- Artefacts: the gated animation result for the chosen route (clip, strip, or rig motion), the gate-stack record, and — for presentations — the three-pass verdict pack with the presenter's judged-size read.
- Homes: artefacts land at the home the job names with their spec and hashes; verdict packs land complete as one artefact.
- Formats: motion authored into a frozen, hashed spec and compiled (D-1397 determinism: twin renders byte-identical); stills presented at judging size.
- Verification: the full gate stack for the route (identity lock, determinism, expression proof, form-realisation comparison, realised-playback proof) run on the exported artefact, not the editor view.
- Failure output: the failure-mode catalogue entry named with the gate that caught it — never a candidate advanced on a partial stack.
