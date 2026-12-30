# Upstream provenance and adaptation notes

## Source

- Upstream: **terkelg/anki-markdown**, skill `anki`, path
  `skills/anki/`, pinned commit
  `f7bb34f16d6f7ee7c23f965c892fb1444df6cb1d`.
- Files adapted: `skills/anki/SKILL.md` and
  `skills/anki/scripts/anki.sh`, read in full as plain text via
  GitHub page text at the pin above. Nothing fetched was executed.
- Licence: **MIT** (repo-root licence file; GitHub-detected "MIT
  License"). A copy is carried in this bundle as `LICENSE`.
- Review of record: hatch
  `~/workspace/skill-batch6-20261219/REVIEW-anki.md` — verdict ADAPT,
  whose adaptation spec this bundle implements.

## What this project skill is

An **adaptation**, not a copy: upstream's mechanism — a thin
`jq`/`curl` wrapper (`scripts/anki.sh`) over the AnkiConnect local
HTTP API (version 6), fourteen actions mapping onto AnkiConnect
verbs, and the atomic-card authoring guidelines — rprojectd in project
wording, with the add-on rendering dialect moved out of SKILL.md
into `references/addon-dialect.md` and the action map into
`references/ankiconnect-actions.md`.

## Changes made in adaptation — each named

1. **Description pruned to distinct branches.** Upstream's
   description piled synonyms onto one branch ("make cards", "add to
   anki", "SRS", "memorize", "remember this") and included the
   over-trigger "learn this", which would fire on any learning
   request. The project description names three distinct branches
   only — author cards from material / manage decks & notes / run a
   review-and-rate pass — and explicitly excludes a general learning
   request that does not ask for cards.
2. **Approval gate carried over in substance.** Upstream's strongest
   element — never add cards without explicit user approval, proposed
   cards shown in full first, separate confirmations for `delete`,
   `update`, and `rate` — is kept, extended to name all four
   mutating classes (add/update/delete/rate) in one gate statement.
3. **Method boundary stated in one line.** SKILL.md states that
   cards bank what problem-first work produced and do not replace
   it — the retention-layer boundary the review required, absent
   upstream.
4. **Second prerequisite named, with a stock fallback.** Upstream's
   preflight named only AnkiConnect, while its hard MUST on the
   `Anki Markdown` note types silently required the companion Anki
   Markdown add-on as well. The project preflight names both
   prerequisites (Anki desktop running + AnkiConnect, and the Anki
   Markdown add-on for its note types), and where the add-on's types
   are absent the skill uses Anki's built-in `Basic`/`Cloze` types
   with plain markdown and states the fallback in the run report.
5. **Numeric ID validation in the script.** Upstream's `review` and
   `rate` interpolated the card ID directly into the JSON string
   (`{"cards":[$1]}`, `{"cardId":$1,...}`) with no validation. The
   project script validates every card/note ID (and the `due` limit)
   as numeric via `require_id` and builds those requests with
   `jq --argjson`, matching the rest of the script; the audit
   extended the same validation to `info`, `update`, and `delete`,
   whose IDs upstream reached JSON through `--argjson`/`tonumber`
   without an explicit check.
6. **`ANKI_URL` documented as localhost-by-design.** The script
   header names the default as deliberate and the environment
   override as a deliberate act by whoever sets it, never a default.
7. **Project path resolution.** Upstream resolved the script through
   the skills.sh harness variable `$SKILL_PATH`; the project SKILL.md
   resolves `scripts/anki.sh` relative to the skill's own directory,
   with no harness variable.

## Not carried

Nothing else executable existed in the upstream skill directory.
The upstream repo is primarily an Anki add-on (TypeScript); only the
companion skill (`SKILL.md`, `scripts/anki.sh`) was in intake scope,
and the add-on itself is a prerequisite the user installs, not part
of this bundle.

## Update path

The upstream pin above is the version of record. Re-intake on an
upstream move is a loop proposal (skill-improvement loop, update
leg), never a silent refresh.
