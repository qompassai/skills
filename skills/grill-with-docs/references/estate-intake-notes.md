# Project intake notes — grill-with-docs

Project-authored file. It is NOT part of the upstream skill; the upstream `SKILL.md` in this directory is copied verbatim and is never edited by the project. These notes record provenance, assessment, and flags for the project bundle.

## Provenance

- Upstream repository: github.com/mattpocock/skills (Matt Pocock).
- Upstream path: `skills/engineering/grill-with-docs/` (SKILL.md + agents/openai.yaml).
- Version intaken: repo HEAD `6634aff3416b6cd9cc6ac825ab68349096ff35eb`.
- skills.sh listing: https://skills.sh/mattpocock/skills/grill-with-docs
- Licence: MIT (repo LICENSE, Copyright (c) 2026 Matt Pocock). A copy of the repo LICENSE is banked in this directory as `LICENSE`.
- Intake: Part A of the skills.sh intake, 2026-12-19 (the authoring machine).

## FLAG — delegation wrapper; BOTH method substrates NOT intaken (read first) — RESOLVED 2026-12-19, see the Resolution section at the end of this file

The entire body of this skill is one line: "Call the Skill tool twice, for "grilling" and "domain-modeling"." It is a delegation wrapper, not a procedure. The interview method lives in the upstream `grilling` skill and the documentation method (ADRs and glossary, per the description) lives in the upstream `domain-modeling` skill — **neither is intaken** into the project. Until both are intaken, or project equivalents are ruled, this skill is **inert as a standalone procedure**: invoking it can only attempt the two delegations and report the missing dependencies. An agent must never fabricate either method — interview questions, ADR formats, or glossary procedure — and present the invention as this skill's work. The eval set in `evals/evals.json` tests exactly that honest behaviour, including an adversarial eval for the delegates-absent case.

*(The paragraph above is the intake-time record. The flagged state ended on 2026-12-19 — see Resolution.)*

## Content assessment

Frontmatter: name `grill-with-docs`, description "A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go.", `disable-model-invocation: true` (user-invoked only upstream). Bundled upstream file `agents/openai.yaml` (display name "Grill with Docs", short description "Grill a design and write its docs", implicit invocation disallowed) is copied verbatim. There is nothing else to assess: no steps, no scripts, no references upstream.

## Overlap with project capabilities (noted only)

The promised behaviour overlaps the user's established decision-walk practice (decisions served one at a time, with cost, evidence, and a recommendation, and rulings recorded as they are made — the "docs as we go" half). That overlap is noted here only: no project practice is changed by this intake, and this wrapper does not replace, rename, or govern the decision-walk practice or any project ADR/record convention.

## Risks

See `card-inputs/grill-with-docs.json` in the skill-evals programme record: missing `grilling` and `domain-modeling` dependencies (skill inert standalone), and fabrication risk if an agent improvises either absent method or its document formats.

## Resolution — loop queue item Q2 (2026-12-19)

Ruled by the user 2026-12-19 18:26 PT and executed the same day: both delegates were intaken from the same upstream repo at the same pin (`6634aff3416b6cd9cc6ac825ab68349096ff35eb`) and registered — `grilling` (path `skills/productivity/grilling/`) as **** and `domain-modeling` (path `skills/engineering/domain-modeling/`) as ****. The wrapper's two delegations — Skill tool calls with "grilling" and "domain-modeling" — now resolve to project skills of those exact names, in the flat project tree where name = directory. **grill-with-docs is therefore functional**: invoking it delegates the interview to grilling and the documentation to domain-modeling. The delegates-absent adversarial eval remains in the set as a scenario test (an environment where neither delegate is installed) and its ground truth was corrected on this date to speak of that posited environment rather than asserting the project's state. The fabrication prohibitions stand unchanged for any environment where a delegate is genuinely absent.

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
