# Pocock's .changeset practice — census 

Source: github.com/mattpocock/skills, `.changeset/` directory and
repo, read 2026-12-20 (cloned shallow to a the authoring machine scratch tree and
read as untrusted data; nothing executed). This is the worked
example the user pointed the project at; SKILL.md's "Pocock's
practice" section states what the project adopts and where it
differs.

## The repo carries no changeset skill

A tree search for "changeset" across the repo's `skills/`, `docs/`,
`README.md`, `CONTRIBUTING.md`, and `AGENTS.md` finds no
changeset-authoring skill or procedure doc. The only hit of
substance is a prose rule in AGENTS.md (no em-dashes anywhere in
the repo's prose, changesets explicitly included). The practice is
carried by the directory itself, the config, and the generated
CHANGELOG — which is why the project's skill has to state it.

## Shape of the repo

- One package: `mattpocock-skills`, `private: true`, version 1.3.2
  at census — a skills collection shipped as a plugin/marketplace
  artefact.
- Scripts: `changeset` (the CLI), and `version` =
  `changeset version && node scripts/sync-plugin-version.mjs` —
  the release act additionally syncs the plugin marketplace
  entry's version with package.json.
- Dev dependencies: `@changesets/cli` ^2.30.0,
  `@changesets/changelog-github` ^0.7.0.

## config.json

```json
{
  "$schema": "https://unpkg.com/@changesets/config@3.1.4/schema.json",
  "changelog": ["@changesets/changelog-github", { "repo": "mattpocock/skills" }],
  "commit": false,
  "privatePackages": { "version": true, "tag": true },
  "fixed": [],
  "linked": [],
  "access": "restricted",
  "baseBranch": "main",
  "updateInternalDependencies": "patch",
  "ignore": []
}
```

Differences from the project default config (schema 4.1.0, plain
changelog generator, no `privatePackages` field): the GitHub
changelog generator with repo pin, and private packages explicitly
versioned and tagged. Both are deliberate fits to a private package
released through GitHub PRs to a marketplace.

## The pending set at census

51 changeset files pending (plus the generated README.md):

- **Filenames are descriptive kebab slugs of the change**:
  `marketplace-version.md`, `implement-commit-before-review.md`,
  `software-factory-frontmatter.md`, `grilling-drop-dont-block.md`.
  No random-words names anywhere in the set.
- **Bumps: 50 `patch`, 1 `minor`** — all against the single package
  name, quoted: `"mattpocock-skills": patch`.
- **Bodies are reader-first release notes**: present tense, the
  affected skill named in backticks, what the user of the skill
  now gets, written at the change. Examples :
  - "`implement` now commits before calling `code-review`, which
    only diffs committed work. Review fixes go in a commit on top."
  - "`software-factory` now installs with `npx skills add`: its
    description is quoted, so strict YAML parsers no longer read
    the colon in it as a nested mapping and skip the skill."
  - Contributor credit in the body where earned: "Thanks to
    @mrpops2ko."

## The CHANGELOG it produces

`CHANGELOG.md` at census head is 1.3.2, a long run of "Patch
Changes" entries, each carrying its PR link and commit hash (the
changelog-github generator) and the changeset body as the entry
text — the proof that the body is written for the changelog reader,
because the body *is* the changelog entry, verbatim.

## What the project takes, and what it does not

Adopted into SKILL.md: descriptive filenames; one entry per
change, declared at the change; patch-dominant cadence (no bump
inflation); contributor credit in the body; reader-first bodies.

Not adopted: the changelog-github generator as a default (project
default stays the plain generator; a GitHub-PR-flow repo may adopt
it deliberately); the single-package private-repo shape (project
repos span three versioning registers and include Rust ledger
repos, which his repo never models).

## Correction — 2026-12-21

The published copy of this bundle carried a falsified upstream
attribution, introduced by the blanket name scrub applied at
publishing: the upstream author's first name was replaced, so
the skill body read "the user Pocock's skills repo" (SKILL.md).
It now reads "Matt Pocock's skills repo", matching the upstream
licence of record. The upstream author is Matt Pocock
(github.com/mattpocock/skills); he is not the user of this
skill. Correction ruled by the Owner 2026-12-21 (Decision 19).
