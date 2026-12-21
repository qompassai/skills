# Project intake notes — grilling

Project-authored file. It is NOT part of the upstream skill; the upstream `SKILL.md` in this directory is copied verbatim and is never edited by the project. These notes record provenance, assessment, and flags for the project bundle.

## Provenance

- Upstream repository: github.com/mattpocock/skills (Matt Pocock).
- Upstream path: `skills/productivity/grilling/` (SKILL.md + agents/openai.yaml).
- Version intaken: repo HEAD `6634aff3416b6cd9cc6ac825ab68349096ff35eb` — the same pin as the batch-1 intake of the grill pair.
- skills.sh listing: https://skills.sh/mattpocock/skills/grilling
- Licence: MIT (repo LICENSE, Copyright (c) 2026 Matt Pocock). A copy of the repo LICENSE is banked in this directory as `LICENSE`.
- Intake: loop queue item Q2, ruled by the user 2026-12-19 18:26 PT (the authoring machine).

## Role in the project

This is the method substrate the batch-1 wrappers delegate to: `grill-me` () calls the Skill tool with "grilling", and `grill-with-docs` () calls it as one of its two delegates. Intaking this skill is what makes both wrappers functional; their cards and these notes' counterpart files record the resolution.

## Content assessment

Frontmatter: name `grilling`, description "Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases." Model-invoked (no `disable-model-invocation`). The body is a complete, self-contained procedure: map the subject as a design tree; work it in rounds over the frontier (decisions whose prerequisites are settled); number each question and give a recommended answer worded so "yes" accepts it; look facts up yourself (dispatching a fresh-context sub-agent) rather than asking the user; put only decisions to the user; do not act on the outcome until the user confirms a shared understanding. Bundled upstream file `agents/openai.yaml` (display name "Grilling", short description "Stress-test thinking a round of questions at a time") is copied verbatim. No scripts, no references upstream, no credential surface, no external calls instructed.

## Flags

None adverse. Two observations, recorded not as defects:

1. **Fact-finding by sub-agent dispatch.** The skill instructs dispatching a sub-agent with a fresh context window to find facts. That is ordinary project practice (pass dispatch) and stays subject to the project's standing dispatch discipline; the skill grants no authority beyond it.
2. **Act-only-on-confirmation.** The skill's closing rule — do not act until the user confirms shared understanding — aligns with, and does not replace, the project's approval discipline for consequential acts.

## Overlap with project capabilities (noted only)

The method is the substrate of the user's decision-walk practice (decisions one at a time, with a recommendation) generalised into rounds over a frontier. Noted as overlap only: no project practice is changed by this intake, and the loop's queue format already borrows this shape (see LOOP-DESIGN.md).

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
