# Project intake notes — domain-modeling

Project-authored file. It is NOT part of the upstream skill; the upstream files in this directory are copied verbatim and are never edited by the project. These notes record provenance, assessment, and flags for the project bundle.

## Provenance

- Upstream repository: github.com/mattpocock/skills (Matt Pocock).
- Upstream path: `skills/engineering/domain-modeling/` (SKILL.md + ADR-FORMAT.md + GLOSSARY-FORMAT.md + agents/openai.yaml).
- Version intaken: repo HEAD `6634aff3416b6cd9cc6ac825ab68349096ff35eb` — the same pin as the batch-1 intake of the grill pair.
- skills.sh listing: https://skills.sh/mattpocock/skills/domain-modeling
- Licence: MIT (repo LICENSE, Copyright (c) 2026 Matt Pocock). A copy of the repo LICENSE is banked in this directory as `LICENSE`.
- Intake: loop queue item Q2, ruled by the user 2026-12-19 18:26 PT (the authoring machine).

## Role in the project

Second delegate of `grill-with-docs` (), which calls the Skill tool twice — for "grilling" and "domain-modeling". Intaking this skill is what makes the docs half of grill-with-docs (glossary + ADR production during the interview) functional; the grill-with-docs card and notes record the resolution.

## Content assessment

Frontmatter: name `domain-modeling`, description "Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR." Model-invoked. The body is the active discipline: challenge terms against the existing GLOSSARY.md, sharpen fuzzy language into canonical terms, stress-test relationships with concrete scenarios, cross-reference claims against the code, update GLOSSARY.md inline the moment a term resolves (format in the bundled GLOSSARY-FORMAT.md), and offer ADRs sparingly — only when a decision is hard to reverse, surprising without context, and the result of a real trade-off (format in the bundled ADR-FORMAT.md). File structure covers single-context (root GLOSSARY.md + docs/adr/) and multi-context (GLOSSARY-MAP.md) repos, created lazily. Bundled upstream file `agents/openai.yaml` (display name "Domain Modeling", short description "Build and sharpen a domain model") is copied verbatim. No scripts, no credential surface, no external calls instructed.

## Flags

None adverse. One boundary observation, recorded not as a defect:

1. **It writes project files as its normal operation.** Glossary and ADR files are written inline during a session, in the repo the session is working in. That is the skill's purpose; in the project those writes stay subject to the standing disciplines that govern any repo write (git-wip-guard before destructive git operations, per-push confirmation for the user's repos). The skill itself instructs nothing destructive: superseded ADRs are deleted only in the git-keeps-it sense its format file describes, and the project's own removal discipline governs any actual removal.

## Overlap with project capabilities (noted only)

The project keeps its durable records in memory files, programme records, and decision logs rather than per-repo GLOSSARY.md/ADR files; this skill's artefacts are repo-local and serve the repo being worked in. The overlap is noted only: no project record practice is changed by this intake, and no fold is proposed.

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
