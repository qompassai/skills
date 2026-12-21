# Project intake notes — write-a-skill

Project-authored file. It is NOT part of the upstream skill; the upstream `SKILL.md` in this directory is copied verbatim and is never edited by the project. These notes record provenance, assessment, and flags for the project bundle.

## Provenance

- Upstream repository: github.com/mattpocock/skills (Matt Pocock).
- Upstream path: `skills/productivity/write-a-skill/SKILL.md`.
- Version intaken: the last upstream version of this skill, commit `221ffca96736afefdc08ca7cf0b3965e9ea83f41`. Single file; no bundled resources upstream.
- skills.sh listing: https://skills.sh/mattpocock/skills/write-a-skill
- Licence: MIT (repo LICENSE, Copyright (c) 2026 Matt Pocock). A copy of the repo LICENSE is banked in this directory as `LICENSE`.
- Intake: Part A of the skills.sh intake, 2026-12-19 (the authoring machine).

## FLAG — superseded upstream

Upstream REMOVED `write-a-skill` in commit `47bde84` and replaced it with a successor skill named `writing-great-skills`. This bundle therefore preserves a skill its author no longer ships. Consequences: no upstream fixes or updates will arrive under this name; if the project wants the author's current guidance it must intake `writing-great-skills` as a separate act. This bundle is retained as intaken, verbatim, under its original name — it is not renamed, folded, or silently updated to the successor.

## SUPERSEDED-BY marking — loop queue item Q1 (2026-12-19)

The separate act the flag above called for has happened. Ruled by the user 2026-12-19 18:26 PT: `writing-great-skills` was intaken (last version under that name, pin `6bcbcb09e2f1ed5fa20b4e890c732ecbb58c6b64`) and registered as ****. Accordingly this skill, **write-a-skill (), is marked SUPERSEDED-BY writing-great-skills** — on this bundle's skill card and in the registry entry for . The historical pin is **retained, not removed**: this bundle stays in the tree verbatim as the record of the predecessor, its SK-ID is never reused, and any removal would be a separate user act. New skill-authoring work should reach for writing-for-agents (and the project's own standards) rather than this skill. Note the successor's own flag: writing-great-skills has itself since been renamed upstream to `writing-for-agents`; its bundle records that, and the user ruled to follow the rename 2026-12-19 19:15 PT — the project rename was executed the same day ( retained).

## Content assessment

A complete, self-contained procedural skill (the only one of the three skills in this intake tranche that is). It prescribes: (1) gather requirements first — task/domain, use cases, scripts-or-instructions, reference materials; (2) draft SKILL.md from a fixed template (frontmatter, Quick start, Workflows, Advanced features), adding reference files past 500 lines and utility scripts for deterministic operations; (3) review with the user. Its normative core is the Description Requirements: max 1024 characters, third person, first sentence states the capability, second sentence is "Use when [specific triggers]" — plus a Review Checklist (description triggers present, SKILL.md under 100 lines, no time-sensitive info, consistent terminology, concrete examples, references one level deep). Frontmatter sets `disable-model-invocation: true`: user-invoked only upstream.

## Overlap with project capabilities (noted, not folded)

This skill overlaps the project's own skill-authoring practice: the project bundle standard in the authoring machine `records/` and FORMAT.md, the project naming conventions, and the eval/card/benchmark apparatus in this very bundle all govern the same act — authoring a skill — with project-specific rules upstream knows nothing of. The overlap is recorded here only. The upstream skill is NOT folded into the project standard and the project standard is NOT amended by it; where they differ (e.g. upstream's under-100-lines SKILL.md and 500-line split threshold versus the project bundle's references/evals/card requirements), project practice governs project skills, and this skill stands as an upstream artefact .

## Risks

See `card-inputs/write-a-skill.json` in the skill-evals programme record: superseded-upstream status, and divergence risk between this skill's authoring rules and the project bundle standard.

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
