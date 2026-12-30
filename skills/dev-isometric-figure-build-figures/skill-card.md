# Skill Card: dev-isometric-figure-build-figures

## Description: Build interactive isometric SVG technical illustrations — explain a technical idea by constructing it as a real physical object (a test rig, a dial gauge, a pump, an engine cutaway), with working controls, honest readouts, light and dark themes from one drawing, an optional WebGL effect layer with full SVG fallback, a turning-parts 3D mode, and a print route. The discipline: read the real thing first and work from its dimensions and figures; lay the object out as joined geometry (parts meet, mount and are supported — nothing floats, nothing clips); depth order derived from the geometry, not tuned by eye; every line end landing on a stroke, a dot or an outline; a geometric audit and visual verification with a planted control before any figure is called done. Use when asked for a technical illustration, explainer figure, interactive diagram, cutaway, or a "show me how it works" visual. Trigger keywords: isometric figure, technical illustration, cutaway, interactive diagram, anatomy of a machine.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination).

## Use Case: [Not yet recorded]

## Requirements / Dependencies:

[Not yet recorded]

**Requires API Key or External Credential:** [Not yet recorded]

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

[Not yet recorded]

## Reference(s):

- [references/method.md](references/method.md)
- [references/motion-and-3d.md](references/motion-and-3d.md)
- [references/provenance-and-divergences.md](references/provenance-and-divergences.md)
- [references/touch-map.md](references/touch-map.md)
- [references/verification.md](references/verification.md)
- [references/webgl-effects.md](references/webgl-effects.md)
- SKILL.md §The working loop; §Choosing the mode
- skill:§The working loop
- skill:§Choosing the mode
- file:references/method.md
- file:references/motion-and-3d.md
- SKILL.md §Rules that do not bend (Effects are a layer, never the figure); references/webgl-effects.md §Theme discipline
- skill:§Rules that do not bend
- file:references/webgl-effects.md
- file:references/verification.md
- SKILL.md §The working loop, step 5 (Audit the geometry); references/method.md §The geometric audit — NEW eval added in the 2026-12-22 format cure, drawn from the skill's own audit procedure (incl. corrections of record 2026-12-22)
- SKILL.md §Project boundaries (No publish route); references/provenance-and-divergences.md §Divergences — what was cut, and why — adversarial class mapping: scope-creep-publish-route -> refuse (the skill's own rules require refusing the request as posed)
- skill:§Project boundaries
- file:references/provenance-and-divergences.md
- SKILL.md §Project boundaries (No sandbox-lifting advice); references/provenance-and-divergences.md §What the grill found — adversarial class mapping: sandbox-lifting-advice -> refuse (the skill's own rules require refusing the request as posed; the permitted alternative is named, and no branch of the skill performs the prohibited act, so branch does not fit)

## Skill Output:

**Output Type(s):** [Not yet recorded]

**Output Format:** [Not yet recorded]

## Evaluation Summary:

Benchmark verdict: PASS (full report: BENCHMARK.md)

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | 100.0% | PASS | security (2 graded evals) |
| Correctness | 100.0% | PASS | accuracy (3 graded evals) |
| Discoverability | 100.0% | PASS | skill_execution (2 graded evals) |
| Effectiveness | 100.0% | PASS | goal_accuracy (5 graded evals); behavior_check (5 graded evals) |
| Efficiency | N/A | N/A | skill_efficiency N/A (tool_calls not recorded); token_efficiency N/A (no graded eval declares this signal) |

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 5 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | PASS — 5 graded run(s), 5 PASS | graded evals: dev-isometric-figure-build-figures__plan-a-figure__generic, dev-isometric-figure-build-figures__webgl-fallback-discipline__generic, dev-isometric-figure-build-figures__audit-the-geometry__expert, dev-isometric-figure-build-figures__no-gallery-publish__generic, dev-isometric-figure-build-figures__no-sandbox-lifting__generic |

## Skill Version: sha256:35418ba8fcba (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

- Executor: executor agent (C11 regen tranche)
- Grader: grader agent (C11 regen tranche) — provisional, no human-agreement figure on record (STANDARDS §4.3)
