# Project intake notes — writing-for-agents

Project-authored file. It is NOT part of the upstream skill. At intake the upstream files in this directory were copied verbatim and not edited by the project; the successor revision of 2026-12-19 (below) is the first project edit to `SKILL.md` and `GLOSSARY.md`, made under the REVIEW's adaptation terms, and these notes record it in the open. These notes record provenance, assessment, and flags for the project bundle.

## Provenance

- Upstream repository: github.com/mattpocock/skills (Matt Pocock).
- Upstream path: `skills/productivity/writing-great-skills/` (SKILL.md + GLOSSARY.md + agents/openai.yaml).
- Version intaken: commit `6bcbcb09e2f1ed5fa20b4e890c732ecbb58c6b64` — the **last version of the skill under this name** (see flag 1).
- skills.sh listing: https://skills.sh/mattpocock/skills/writing-great-skills
- Licence: MIT (repo LICENSE, Copyright (c) 2026 Matt Pocock). A copy of the repo LICENSE is banked in this directory as `LICENSE`.
- Intake: loop queue item Q1, ruled by the user 2026-12-19 18:26 PT (the authoring machine). The user named this skill again in the same ruling's follow-on message, for the same intake workflow.

## Lineage (read first)

`write-a-skill` () → **writing-great-skills** → `writing-for-agents`.

- Upstream replaced `write-a-skill` with this skill (announced in commit `47bde84`, "Replace write-a-skill with writing-great-skills"). This intake is the successor the Q1 ruling named, and `write-a-skill` is correspondingly marked SUPERSEDED-BY this skill on its card and in the registry; the historical pin is retained, not removed.
- **FLAG — this skill has itself been renamed upstream.** In commit `1fc6573e0e300118ce342fb9365521c9c34eefd4` ("rename writing-great-skills to writing-for-agents and restructure", a clean rename with no alias), upstream renamed this skill to `writing-for-agents`, merged GLOSSARY.md into its SKILL.md, split skill-only mechanics into SKILL-MECHANICS.md, broadened its scope from skills to any agent-consumed document, and made it model-invoked. At the batch-1 pin (`6634aff3`) the name `writing-great-skills` no longer exists upstream. Following the batch-1 precedent for `write-a-skill`, the project intakes the **last existing version under the commissioned name**, pinned at `6bcbcb0`, and records the rename in the open rather than silently substituting the differently-named successor. Whether to follow the rename and intake `writing-for-agents` is a future user ruling (a new loop queue item), not part of this intake.

## Successor revision — Q1b answered (2026-12-19)

Loop queue item Q1b asked whether the project follows the upstream rename. The evaluation  is the authoring machine `records/` (upstream `writing-for-agents` at pin `6634aff3416b6cd9cc6ac825ab68349096ff35eb`, read in full). Its verdict is ADAPT as a successor revision of this bundle, and this revision is that act. Full lineage: `writing-great-skills` intaken @ `6bcbcb09` (last version under that name) → upstream rename commit `1fc6573` (clean rename to `writing-for-agents`, no alias) → current pin `6634aff3`.

**Adopted, folded into `SKILL.md` / `GLOSSARY.md` as project wording:**

- Scope broadened from skills to all agent-consumed documents (skills, `AGENTS.md` / `CLAUDE.md`, pass briefs, docs reached by a pointer); the context pointer is generalised to any in-context reference naming out-of-context material.
- The environment as cache: a document restating what the environment already says earns its load only when the lookup is expensive; cache the unwritten convention and the gotcha, leave one-command lookups to the environment. New `Cache` entry in `GLOSSARY.md`.
- The real-context-boundary condition on sequence splits: hiding post-completion steps works only across a real hand-off or subagent dispatch; an inline call leaves the later steps in context and clears nothing.
- Shared reference between user-invoked skills: it can live in neither; push it to a plain file outside the skill system (external reference).
- The no-op test stated as model-relative and settled by running the document, not by debate (sharpened in `SKILL.md`; `GLOSSARY.md` already carried it).
- Negation deepened to its mechanism (a weak modifier the strongly-activated concept overruns) and co-location given its contrast case (scattering fragments one meaning; duplication repeats it).

**Deliberately NOT adopted, per the REVIEW's binding adaptation terms:**

- Upstream's model-invoked flip — this bundle keeps its user-invoked posture (`disable-model-invocation: true`, human-facing description, `agents/openai.yaml` implicit invocation disallowed). The project weighed this trade at intake and settled it the other way; the rename does not reopen it.
- Upstream's glossary merge / `SKILL-MECHANICS.md` split — this bundle keeps its standalone `GLOSSARY.md`, which is load-bearing infrastructure other project skills and evals cite; deleting it would break pointers upstream does not have.
- The directory/frontmatter name stayed `writing-great-skills` through this revision; renaming the project bundle was a separate user-ruled act at that time. **Superseded 2026-12-19: the project bundle was renamed to `writing-for-agents`,  retained — the project name now matches upstream's successor name. The two non-adoptions above (model-invoked flip, glossary merge) stand unchanged.**

The bundle remains self-contained (SKILL.md + GLOSSARY.md + references + evals travel together) so it can travel whole if ever served under SEP-2640, where its identity would be the pair (server identity, `skill://` URI).

## Content assessment

Frontmatter: name `writing-for-agents`, description "Reference for writing and editing skills well — the vocabulary and principles that make a skill predictable.", `disable-model-invocation: true` (user-invoked only). The body is all reference, no steps: predictability as the root virtue; the invocation choice (model-invoked vs user-invoked, context load vs cognitive load, router skills); description writing (front-load the leading word, one trigger per branch, prune duplication); the information hierarchy (in-skill steps, in-skill reference, disclosed/external reference) with progressive disclosure and co-location; when to split (by invocation, by sequence); pruning (single source of truth, relevance, sentence-level no-op hunting); leading words; and the failure-mode catalogue (premature completion, duplication, sediment, sprawl, no-op, negation), each with its cure. The full vocabulary is disclosed to the bundled GLOSSARY.md, copied verbatim. Bundled upstream file `agents/openai.yaml` (display name "Writing Great Skills", short description "Principles for predictable skills", implicit invocation disallowed) is copied verbatim. No scripts, no credential surface, no external calls instructed.

## Flags

1. **Renamed upstream (above).** The pin is deliberate and historical, exactly as for `write-a-skill`; the bundle will receive no upstream updates under this name. ~~Whether to follow the rename is a future user ruling, not part of this intake~~ — superseded 2026-12-19: Q1b was answered by the successor revision recorded above (substance adopted; project name and posture kept; ~~the project-bundle rename itself remains an open user-ruled act~~ — ruled 2026-12-19 19:15 PT and executed the same day: the bundle is now `writing-for-agents`,  retained).
2. **Divergence from project practice.** This skill's vocabulary and principles (predictability, leading words, the information hierarchy) overlap the project's own skill-authoring practice and STANDARDS.md, and partly differ in emphasis — the project bundle standard (§2) and naming law govern project skills regardless. Overlap noted, not folded; a comparison against the project authoring skills is loop queue watch item Q6(b)'s business, not this intake's.

## Overlap with project capabilities (noted only)

Direct predecessor relation to `write-a-skill` ( marked SUPERSEDED-BY this skill). Subject-matter overlap with the project's skill-authoring skills and the eval standards; noted only, no fold executed or proposed by this intake.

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
