# Ground truth — what the adaptation rests on

Read in full during the intake (hatch
`~/workspace/humanoit-re-20261220/seat/repo/`, static reading only; no
source code was executed):

- All 12 humanoit SKILL.md files (anime, body, clothing, face, feet,
  fitting, hair, hands, smoothing, stylization, tripo, wizard) —
  1,132 lines; the fitting method in SKILL.md §"The honesty contract"
  and steps 1–7 is re-derived from the fitting, body, face, hands,
  feet, tripo and stylization skills' shared procedures.
- `skills/humanoit-fitting/references/measure.md` — the section,
  comparison and measured-probe protocols behind steps 4–5.
- `src/body/parameters.js` — the 30-slider → MHR-basis mapping behind
  the adaptation map's design patterns (clearance-in-pose, coupling
  guards, asymmetric response).
- `src/character/anatomy.js` — basis-energy region masks and the
  twist-joint table (alignment table rows 9–10, reference-only).
- `mcp/SKILL.md` — the `expected`-value batch pattern and the
  capture/measurement discipline, re-stated in project terms.
- Project surfaces named in the skill were verified against their own
  skills of record on 2026-12-20: the lumen factory skill
  (`ai-mcp-mcp-skill-over-mcp-async-drive-lumen-sprite-to-3d`:
  foundry spec, build_character.py D-654 builder, Fac_ panel algebra,
  R-6 springs, A10.1/A10.2 gates) and the fathom mesh skill
  (`ai-mcp-mcp-skill-over-mcp-async-inspect-fathom-meshes`: the six
  census tools with their call shapes and refusal behaviour).

NOT yet proven: no character has been fitted end-to-end under this
skill on the factory route. The evals are authored against the
method's named failure modes; the first graded run is the skill's
open item (see BENCHMARK.md).
