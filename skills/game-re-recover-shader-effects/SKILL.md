---
name: game-re-recover-shader-effects
description: >-
  Recover a shipped shader's effect from its artefacts and re-author it as a
  clean-room, frozen, deterministic effect specification: census the title's
  shaders and property contracts, resolve the compiled programs and decompile
  them to shader mathematics, disassemble the containers for signatures and
  reflection, then write the recovered effect as a specification (inputs,
  uniforms and their defaults, the mathematics per stage, keyword-variant
  behaviour) an engine author can implement without reading the original
  source, which does not survive shipping. Use when a title's shader effect
  must be understood, specified, or rebuilt in the fleet's engines (torogao /
  lumen / meister / ardor), when a closure census needs the shader class
  reconciled to a recovered specification, or when a shader-driven animation
  effect must be frozen into deterministic data. Trigger keywords: recover
  shader effect, shader reverse engineering, effect specification, shader RE,
  shader-driven animation.
compatibility: Requires the fathom shader tools (census_unity_shaders, resolve_unity_shaders, disassemble_shader_bytecode, extract_unity_shaders) over a held title's staged artefacts; engine implementations land in each engine's own tree.
metadata:
  origin_lane: shader-capability-20261220
  covers_tools:
    - "census_unity_shaders"
    - "resolve_unity_shaders"
    - "disassemble_shader_bytecode"
    - "extract_unity_shaders"
  generated_from: shader-capability programme 2026-12-20 (fathom main da84dcf) + the Maji_Iki §1.11 recovery of record
---

# Recover a shader effect — from compiled artefacts to a frozen specification

> The operating surface for the four fathom tools is the sibling
> skill `ai-mcp-mcp-skill-over-mcp-async-census-fathom-shaders`.
> This skill is the workflow that turns their output into a
> recovered effect: the deliverable is a specification an engine
> author can build from, not a pile of decompiled text.

## The honesty contract (read first, it governs every step)

- A shipped game does not contain its shaders' source. The
  ShaderLab / HLSL text, its identifier names, and its comments
  were stripped at build time and are **unrecoverable** — any
  workflow step that claims them is fabricating.
- What IS recoverable, and is the legitimate object of this
  workflow: the **property contract** (names, types, defaults —
  these ship in the parsed form), the **compiled programs'
  mathematics** (signatures, constants, bound resources, and the
  arithmetic the GPU runs, via validated carving + decompilation),
  and the **behaviour** (what the effect does to pixels over time,
  checkable against the running title or its recorded oracles).
- A recovered specification states the mathematics and the
  behaviour. It never presents decompiled text as the original
  source, and it names every place where behaviour was inferred
  rather than read.

## The workflow

1. **Census the population** (`census_unity_shaders`): which
   shaders exist, their property contracts, their program-format
   verdicts, and which Materials bind them. The effect you are
   recovering is identified by (file, path_id) plus its bound
   Materials — never by a bare path_id, which repeats across files.
2. **Resolve the programs** (`resolve_unity_shaders`): validated
   tail scan, DXBC carving, decompilation. Record per program:
   stage, shader model, the decompile route that produced the text
   (HLSL / GLSL / D3D assembly), and the output hash. A shader
   whose tail does not validate stays metadata-only — its
   specification is written from the property contract and
   behaviour alone, and says so.
3. **Disassemble for the contract** (`disassemble_shader_bytecode`
   on the carved programs): input/output signatures (the exact
   semantics and masks crossing each stage boundary), RDEF
   reflection (constant buffers, their variables and types, bound
   resources and bind points). The signature + reflection record
   is the ground the decompiled mathematics is read against —
   where the two disagree, the container wins and the disagreement
   is recorded.
4. **Write the effect specification** (the deliverable), with one
   section per item, each traceable to its evidence:
   - **Identity**: title, build, (file, path_id), shader name from
     the tail, bound Materials, program inventory (count by stage).
   - **Property contract**: the census walk's properties verbatim
     (names, types, defaults, attributes) — these are the effect's
     public parameters.
   - **Stage mathematics**: per program, the computation in plain
     mathematical form (what is sampled, what is combined, what is
     written), derived from the decompiled text and checked against
     the signatures. Keyword variants are separate programs; group
     them by their shared mathematics and name the deltas.
   - **Animation behaviour**: if the effect is time-driven, the
     time input (which uniform/clock feeds it) and the motion it
     produces, stated as a deterministic function of the declared
     parameters — see the freeze rule below.
   - **Unrecovered / inferred**: every gap named — a program that
     did not decompile, a constant whose role is inferred, a
     behaviour read from observation rather than code.
5. **Verify against an oracle.** A specification is a claim; it
   needs a check that can fail. In order of strength: the title's
   own recorded oracles (the Maji_Iki MAP §B pattern — behavioural
   facts recorded from the running game), a re-run of the title
   observing the effect, or a reimplementation rendered against
   reference captures. State which oracle was used and what it
   checked; a specification with no oracle is labelled UNVERIFIED.
6. **Hand off to the engine author.** The specification — never
   the decompiled text — is what crosses into torogao / lumen /
   meister / ardor authoring (WGSL/GLSL/HLSL Tiger Style skills).
   Engine separation binds: each engine's implementation is
   authored in its own tree from the same specification; no
   recovered code is copied into either.

## The freeze rule (shader-driven animation)

Fleet doctrine: shipped animation is a frozen deterministic spec
compiled to data (D-1397). A recovered time-driven shader effect
therefore freezes as **parameter curves and closed-form
mathematics over declared inputs** — the time uniform's role, the
period/phase/amplitude the constants prove, the exact combination
formula — never as "the decompiled loop, re-run". If the effect's
motion cannot be stated deterministically from the recovered
mathematics, that is an Unrecovered item in the specification, not
a licence to approximate silently.

## Closure-census disposition

For a title's shader class, this workflow's output reconciles as:
**extracted → adapted** when a recovered specification exists and
is oracle-checked (the specification is the adaptation artefact;
its engine implementation lands under the engine's own programme),
**metadata-only** when the tail did not validate (named, with the
reason), and never "recovered" on the strength of decompiled text
alone without the signature/reflection cross-check of step 3.

## Worked anchor — Maji_Iki §1.11 (2026-12-20)

The class that forced this capability: 66 shaders in the 0.551
build (60 in 0.470), previously recoverable only as names and
property metadata through an outside oracle reader. Under this
workflow: census walked all 66 (391 properties, 0 unresolved;
the reference shader `UI/Unlit/DetailAdd` at 22 properties with
exact defaults, 14 bound Materials); resolve carved 459 D3D11
programs (decompile census run) and the sibling lane's sweep
decompiled the population; a carved vertex program disassembled
to its exact signatures. Residuals, named: the 0.470 generation's
parsed-form walk is unproven (its SerializedFiles were not on the
machine — the walk ships generation-gated and the 0.470 census is
payload+tail only until its artefacts are staged); operand-level
text disassembly is the disassembler's named v2, not this rung.

## Guardrails

- Preconditions: the title's shader artefacts are staged and the effect is identified by (file, path_id) plus its bound Materials — never by a bare path_id.
- Forbidden: presenting decompiled text as the original source (it does not survive shipping and claiming it is fabrication); copying recovered code into any engine tree (the specification crosses, never the code); calling an effect recovered on decompiled text alone without the step-3 signature/reflection cross-check.
- Stop conditions: a program whose tail does not validate stays metadata-only; where decompiled text and container disagree, the container wins and the disagreement is recorded — never silently resolved.
- user-escalation: a specification with no oracle is labelled UNVERIFIED; accepting an UNVERIFIED specification for a closure census is the user's call.

## Outputs

- Artefacts: the recovered effect specification — identity, property contract verbatim, stage mathematics per program with keyword-variant deltas, animation behaviour as deterministic mathematics, and the Unrecovered / inferred list.
- Homes: the title's closure-census record set; the specification is what crosses to the engine author, in the engine's own tree.
- Formats: the specification as a structured document with one section per workflow step-4 item, each traceable to its evidence (census row, program hash, signature/reflection record).
- Verification: the step-5 oracle check, named in the specification (recorded oracles, a re-run observation, or a reimplementation against reference captures); no oracle means the specification is labelled UNVERIFIED.
- Failure output: a metadata-only disposition with its reason for an unvalidated tail, and named Unrecovered items — never an approximation presented as recovered.