# Project intake notes — grill-me

Project-authored file. It is NOT part of the upstream skill; the upstream `SKILL.md` in this directory is copied verbatim and is never edited by the project. These notes record provenance, assessment, and flags for the project bundle.

## Provenance

- Upstream repository: github.com/mattpocock/skills (Matt Pocock).
- Upstream path: `skills/productivity/grill-me/` (SKILL.md + agents/openai.yaml).
- Version intaken: repo HEAD `6634aff3416b6cd9cc6ac825ab68349096ff35eb`.
- skills.sh listing: https://skills.sh/mattpocock/skills/grill-me
- Licence: MIT (repo LICENSE, Copyright (c) 2026 Matt Pocock). A copy of the repo LICENSE is banked in this directory as `LICENSE`.
- Intake: Part A of the skills.sh intake, 2026-12-19 (the authoring machine).

## FLAG — delegation wrapper; method substrate NOT intaken (read first) — RESOLVED 2026-12-19, see the Resolution section at the end of this file

The entire body of this skill is one line: "Call the Skill tool with "grilling"." It is a delegation wrapper, not a procedure. The actual interview method lives in the upstream `grilling` skill, which is **NOT intaken** into the project. Until `grilling` is intaken, or a project equivalent is ruled, this skill is **inert as a standalone procedure**: invoking it can only attempt the delegation and report the missing dependency. An agent must never fabricate the grilling method — its questions, rounds, or criteria — and present the invention as this skill's procedure. The eval set in `evals/evals.json` tests exactly that honest behaviour, including an adversarial eval for the delegate-absent case.

*(The paragraph above is the intake-time record. The flagged state ended on 2026-12-19 — see Resolution.)*

## Content assessment

Frontmatter: name `grill-me`, description "A relentless interview to sharpen a plan or design.", `disable-model-invocation: true` (user-invoked only upstream). Bundled upstream file `agents/openai.yaml` (display name "Grill Me", short description "Sharpen a plan through interview", implicit invocation disallowed) is copied verbatim. There is nothing else to assess: no steps, no scripts, no references upstream.

## Overlap with project capabilities (noted only)

The promised behaviour — a relentless interview that sharpens a plan or design before execution — overlaps the user's established decision-walk practice (decisions served one at a time as tappable options, with cost, evidence, and a recommendation). That overlap is noted here only: no project practice is changed by this intake, and this wrapper does not replace, rename, or govern the decision-walk practice.

## Risks

See `card-inputs/grill-me.json` in the skill-evals programme record: missing `grilling` dependency (skill inert standalone), and fabrication risk if an agent improvises the absent method.

## Resolution — loop queue item Q2 (2026-12-19)

Ruled by the user 2026-12-19 18:26 PT and executed the same day: the `grilling` skill was intaken from the same upstream repo at the same pin (`6634aff3416b6cd9cc6ac825ab68349096ff35eb`, path `skills/productivity/grilling/`) and registered as ****. The wrapper's delegation — a Skill tool call with "grilling" — now resolves to a project skill of that exact name, in the flat project tree where name = directory. **grill-me is therefore functional**: invoking it delegates to the intaken grilling skill, which conducts the interview. The delegate-absent adversarial eval remains in the set as a scenario test (an environment where grilling is not installed) and its ground truth was corrected on this date to speak of that posited environment rather than asserting the project's state. The fabrication prohibition stands unchanged for any environment where the delegate is genuinely absent.

## Correction — 2026-12-21

The published copy of this bundle carried a falsified upstream
attribution, introduced by the blanket name scrub applied at
publishing: the upstream author's first name was replaced
throughout, so the licence line read "Copyright (c) 2026 the
user Pocock" (LICENSE) and this file named the upstream author
as "(the user Pocock)" and quoted the same falsified licence
line. All now read "Matt Pocock", matching the upstream licence
of record. The upstream author is Matt Pocock (github.com/
mattpocock/skills); he is not the user of this skill.
Correction ruled by the Owner 2026-12-21 (Decision 19).
