# Project .changeset practice — census 

Censused firsthand 2026-12-20 (the workstation mirrors  under
`~/.GH/`, the authoring machine citations name the machine: the workstation). This is the
project's live convention the skill describes; where live practice
and the skill's inherited text disagreed, practice governed and
the skill was corrected.

## Rollout 

The convention landed wide on 2026-12-18 (pass
records/). The establishing commit for the
qompass.ai site tree is `b260106` — "chore: add .changeset/
change-intent ledger" (2026-12-18) — which added only
`.changeset/config.json` and `.changeset/README.md`. Its commit
message and README cite the governing skill by its rollout-era
name `local-changesets`; that name is retired and the governing
skill is this one (). The night-school `.changeset/README.md`
carries the same stale citation (follow-on cure named in the
2026-12-20 record; the README text itself is otherwise the
project's own statement of the convention):

> In this collection the folder is the repo's change-intent ledger:
> every change that alters behaviour, an API, or shipped artefacts
> adds one small markdown file here declaring the packages it
> touches, the bump each deserves, and a user-facing message that
> becomes the CHANGELOG entry.

## The project default config

Every censused project repo carries the identical config
(schema `https://unpkg.com/@changesets/config@4.1.0/schema.json`):
plain `"changelog": "@changesets/cli/changelog"`, `"commit": false`,
empty `fixed`/`linked`/`ignore`, `"access": "public"`,
`"baseBranch": "main"`, `"updateInternalDependencies": "patch"`.
Verified identical in fathom, gunsmith, rose, night-school, and
the qompass.ai `b260106` commit.

## Live entries — the filename and body practice

- the workstation `~/fathom/.changeset/l1-memscan-seat-spine.md` —
  `"fathom": minor`; body describes the new scan family in user
  terms.
- the workstation `~/gunsmith/.changeset/xdg-resolve-fold.md` —
  `"gunsmith": patch`; body explains an internal fold and states
  plainly the tool surface is unchanged (a patch that says why it
  is only a patch).
- the workstation `~/app` —
  one file, two frontmatter lines (`~/app`,
  `~/app`); body names the new API
  (`SpringWorld::step_with_orientations`), states what is
  bit-identical to before, and names the new crate landing with it.
  This is the project's multi-package worked example.
- the workstation `~/rose/.changeset/` — config + README, no
  pending entries at census.

Filenames in every live project entry are descriptive kebab slugs.
No project repo  uses a random-words filename — the fact
that corrected the skill's inherited filename rule on 2026-12-20.

## Repos carrying .changeset/ at census

fathom, gunsmith, rose, qompass.ai (site tree). Worktree
copies are the same ledger seen from a worktree, not separate
conventions.

## The standing miss the landing check answers — cured 2026-12-20

The qompass.ai S3 landing of 2026-12-20 (local main FF to
`390e740`, pushed) added no `.changeset/` entry although `b260106`
had established the convention in that tree — a user-visible
change landed with no declared intent. The user ruled the
retroactive cure the same day, and the entry was added as this
skill's first live use: `.changeset/wasm-size-profile-split.md`
(`'qompass-ai': patch`), honestly marked retroactive in its body,
carrying the pilot's gate numbers (build wall 130.63 s → 72.87 s;
WASM 500,947 → 489,930 B, 97.80% of baseline), committed on main
as `841dfe8766e69b5b8a93027cfbdd2a83b1945bc5` and read back
identical from origin. The miss now stands as the worked example
of both halves of the discipline: the landing check that would
have caught it before the declaration of completeness, and the
retroactive-entry shape (SKILL.md) that cured it after — not as
an open item.
