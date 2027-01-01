---
name: dev-typescript-changesets-declare-changes
license: MIT
description: >-
  Declare change intent the changesets way: one markdown file per change in
  .changeset/, naming the packages touched, the bump each deserves, and the
  user-facing CHANGELOG message. Covers authoring a changeset, bump semantics
  against the project's versioning registers (dev SemVer 0.x, production
  SemVer ≥1.0, CalVer apps), the version-packages flow, and config anatomy —
  plus the honest split: @changesets/cli is the real release mechanism in
  JS/TS repos; in Rust repos the artefact is a change-intent ledger the
  collection's release discipline reads. Also covers amending a pending entry
  versus adding a second, and the landing check: no user-visible change is
  complete without its entry. Use when a change needs a changeset, changelog
  entry or version bump, a pending changeset needs amending, a landing's
  release paperwork needs checking, or .changeset/ is being set up in a repo.
  Trigger keywords: changeset, .changeset, amend a changeset, changelog entry,
  version bump, version packages, @changesets/cli.
compatibility: Requires a git repository; @changesets/cli under Node/pnpm is the real release mechanism in JS/TS repos — in Rust repos the changeset file is a change-intent ledger only and no CLI runs. No host service or account is required to author an entry.
metadata:
  domain: publishing
---

# Changesets — change intent, declared once, at the change

A changeset is a small markdown file in a repo's `.changeset/`
directory that declares three things about a change: which packages
it touches, the semver bump each one deserves, and a user-facing
message. The message is not a commit message — at release time it
becomes the CHANGELOG entry, verbatim. Declaring intent at the
change, while the author still knows its impact, is the entire
point: nobody reconstructs bump decisions from a git log later.

Every change that alters a package's behaviour, API, or shipped
artefacts carries a changeset. Pure internal changes (CI, docs-only,
test-only) that no consumer can observe do not need one — when in
doubt, write the changeset; an unnecessary one is deleted at review,
a missing one is discovered at release.

## The landing check — is a changeset owed?

Before declaring any landing, merge, or pass close complete in a
repo that carries `.changeset/`, check the change against the
directory: either a changeset file rides with the change, or the
change is internal-only under the test above and that reason is
stated in the landing record. A user-visible change with no entry
is an incomplete landing, not a paperwork detail to sweep later —
flag it and draft the entry from the change itself (the diff and
the author's own account of its impact), then land the two
together. This check is what the skill exists to make routine: the
project's first miss under the convention (a site feature landing
that added no entry) is the standing example in
references/project-practice.md.

## Retroactive entries — the user-ruled cure shape

The landing check's rule is that the entry rides with the change.
The one exception is a cure the user explicitly rules for a
change that already landed without its entry. A retroactive entry
is not a quiet backfill; it has a named shape:

- **First body paragraph: the ordinary user-facing message** —
  exactly what the entry would have said at the change (it still
  becomes the CHANGELOG entry verbatim at release).
- **Second body paragraph: the retroactive declaration** — states
  plainly that the entry is retroactive, and names the landed
  commit and the landing date it declares intent for.

The bump is read as usual, against the register and the rules
below (a build-only landing is `patch` — see Bump semantics).
This shape applies *only* to user-ruled cures for already-landed
changes; it never licenses landing first and papering later.
First live instance: the qompass.ai S3 landing (`390e740`,
2026-12-20) cured the same day by user ruling —
`.changeset/wasm-size-profile-split.md`, landed as commit
`841dfe8` (see references/project-practice.md).

## Authoring a changeset

In a repo with the changesets CLI available (any JS/TS repo):

```bash
pnpm changeset --empty     # or: npx changeset --empty / yarn changeset --empty
```

Run from the repo root. This creates a randomly-named `.md` file in
`.changeset/` with empty front matter. Then edit the generated file
to add the package bumps and the message, and rename it to the
project's descriptive slug (below).

In a repo without the CLI (every pure-Rust repo here), write the file
by hand with the same shape. The format is identical; only the
generator differs.

**Filenames are descriptive in this project.** Name the file with a
short kebab-case slug of the change itself —
`springs-orientation-channel.md`, `l1-memscan-seat-spine.md`,
`marketplace-version.md` — never a random-words name left as-is.
The CLI's random name is a collision-avoidance device for
high-traffic public repos; here the directory is a ledger a human
scans, and a name that says what the change is earns its keep at
release review. (This corrects the Astro source skill, which
prescribes keeping the generated name; every project repo 
and Pocock's repo both use descriptive names — see the two practice
references.)

## Format

```md
---
'<package-name>': patch
---

<changeset message>
```

- Package names must match the package's real name exactly — the
  `name` field in `package.json` for an npm package, the `[package]
  name` in `Cargo.toml` for a crate.
- Bump types: `patch`, `minor`, or `major` — read against the
  repo's versioning register (next section) before choosing.
- A single changeset file can cover multiple packages: one front
  matter line per package, each with its own bump.
- One changeset per logical change, not per commit and not per PR
  batch. Two unrelated changes in one PR get two files.

## Amending a pending entry vs adding a second one

A changeset file in `.changeset/` is *pending* until a release
consumes it. While it is pending it is a draft , and the
upstream docs bless editing it: add packages, change bump types,
expand the message.

- **Same logical change → amend the pending file.** A fix,
  follow-up, or scope adjustment to a change that has not released
  yet belongs in that change's existing entry: extend the body so
  it describes the change as it will actually ship, and raise the
  bump if the scope grew into a higher class (a fix that became a
  feature is a minor entry, not a patch entry stapled to it). Two
  files describing one change split the changelog entry and invite
  contradictory bumps.
- **Distinct logical change → a second file.** A different feature,
  an unrelated fix, or a change another reader would want called
  out separately gets its own entry, even in the same PR and even
  touching the same package (the upstream docs' stacking rule).
  Same package is not same change.
- **Already consumed → never edit history.** Once a release has
  taken an entry into the CHANGELOG, the file is gone and the entry
  is published fact. A correction to a *released* change is a new
  changeset for the new change; amending the CHANGELOG by hand is
  falsifying the release record.

## Bump semantics — against the project's registers

The bump word is a claim about compatibility, and what it *does* to
the version number depends on which register the repo is in
(project versioning law: development SemVer `0.MINOR.PATCH`;
production apps CalVer `YYYY.MM.PATCH`; production libraries and
MCPs SemVer ≥1.0; crossing registers is the user's act, never a
pass's).

- **SemVer ≥1.0 (production libraries/MCPs):** standard semantics.
  `patch` = bug fix, no API change. `minor` = new capability,
  backwards-compatible. `major` = breaking change: removed or
  altered public API, changed defaults a consumer must react to.
- **Development 0.x:** the `0.` prefix means the breaking slot is
  MINOR. `patch` = fix. `minor` = feature *or* breaking change —
  in 0.x both move MINOR. A changeset asking for `major` on a 0.x
  repo is a proposal to cross into the production register (1.0.0);
  that crossing is the user's act, so flag it in the changeset
  message and stop for his word rather than letting a release apply
  it silently.
- **CalVer production apps:** the bump word does not move the
  number — the release stamps `YYYY.MM.PATCH` from the calendar.
  The word survives as the change's *significance* in the changelog:
  `patch` routine fix, `minor` notable capability, `major` a change
  users must prepare for. Write it for that meaning.
- **Build-only changes (any register):** a change that alters a
  shipped artefact but no behaviour and no API — build-profile or
  codegen settings, packaging, bundling — is `patch`. The artefact
  difference is real (size, load characteristics) but nothing a
  consumer programs against has changed, so it takes the lowest
  class. Instance: the qompass.ai S3 landing's WASM size/profile
  split — shipped bytes changed, behaviour and API did not —
  declared `'qompass-ai': patch`.

## Writing the message

The message is a public CHANGELOG entry. Write it for the package's
**users**, not for code reviewers. Begin with a **present-tense
verb** that completes the sentence "This PR ...": Adds, Removes,
Fixes, Updates, Refactors, Improves, Deprecates.

Describe the change as a user of the package will experience it,
not how it was implemented internally:

```md
// Too implementation-focused
Logs helpful errors if content is invalid

// Better — user-facing impact
Adds logging for content collections configuration errors.
```

Name the specific API (in backticks) when the change is tied to a
recognisable option or function, so a reader can tell whether it
affects them. When the API is not user-facing, describe the use
case or the end result instead.

### Patch updates

One line is usually enough. No end punctuation required unless
writing multiple sentences.

```md
---
'astro': patch
---

Fixes a bug where the toolbar audit would incorrectly flag images as above the fold
```

### New features (minor)

Start with "Adds", name the new API, and describe what users can
now do. Include a code example when it helps:

````md
---
'astro': minor
---

Adds a new, optional property `timeout` for the `client:idle` directive

This value allows you to specify a maximum time to wait, in milliseconds, before hydrating a UI framework component.

```astro
<Button client:idle={{ timeout: 500 }} />
```
````

A feature is an opportunity to write a richer entry — it is the
raw material release notes and announcements are made from.

### Breaking changes (major)

Use verbs like "Removes", "Changes", or "Deprecates". Migration
guidance is **mandatory**: what breaks, what to do instead, a diff
sample when the fix is mechanical. A breaking changeset without
migration guidance is incomplete and is sent back.

```md
---
'astro': major
---

Removes support for Shiki custom language's `path` property. The language JSON file must now be imported and passed to the option instead.
```

Changes to default values must mention the old default, the new
default, and how to restore the previous behaviour.

### Longer changesets

For longer descriptions, divide sections with `####` and deeper
headings — never `##` or `###`. The entry is incorporated into a
CHANGELOG whose own structure already uses the higher levels; a
`##` in your entry breaks the document it lands in.

## The release flow (JS/TS repos, where the CLI is real)

Changesets accumulate in `.changeset/` on the main branch. A
release is a separate, deliberate act:

1. `changeset status` — reports what the pending changesets would
   do: which packages bump, to what, and why. Read it before
   versioning; it is the release's preview.
2. `changeset version` — consumes the pending changeset files,
   bumps each package's version (and the versions of dependents
   whose ranges the bump leaves unsatisfied, per
   `updateInternalDependencies`), writes the CHANGELOG entries,
   and deletes the consumed files. In the standard GitHub setup
   this runs in the changesets/action's standing **"Version
   Packages" PR**: the bot keeps the PR current as changesets land,
   and merging the PR *is* the version act — reviewable like any
   other change.
3. `changeset publish` — publishes the versioned packages to the
   registry (npm), tagging as configured. In the Action flow this
   runs on the Version Packages merge.

Prereleases use `changeset pre enter <tag>` / `pre exit`, which
writes `.changeset/pre.json`; while pre mode is on, `version`
produces `<version>-<tag>.N` numbers. Never hand-edit `pre.json`.

## config.json anatomy

`.changeset/config.json` is the repo's changesets constitution.
The fields that matter:

```json
{
  "$schema": "https://unpkg.com/@changesets/config@4.1.0/schema.json",
  "changelog": "@changesets/cli/changelog",
  "commit": false,
  "fixed": [],
  "linked": [],
  "access": "public",
  "baseBranch": "main",
  "updateInternalDependencies": "patch",
  "ignore": []
}
```

- `changelog` — the changelog generator. The default writes plain
  entries; `["@changesets/changelog-github", { "repo": "owner/name" }]`
  links entries to PRs and contributors on GitHub.
- `commit` — whether `version`/`publish` auto-commit their changes.
  Project default `false`: version changes land as ordinary,
  reviewable commits/PRs, never as bot commits nobody staged.
- `fixed` — groups of packages that always version together, in
  lockstep, sharing one version number. Use only for packages that
  genuinely ship as one unit.
- `linked` — groups that share only the bump *level* (a major in
  one forces major in all) while keeping separate numbers. Rarer
  than `fixed`; do not reach for either speculatively — an empty
  array is the correct default, and groups are added when a repo's
  package family proves it needs them.
- `access` — `"public"` or `"restricted"`: the npm access level
  `publish` requests. Match the repo: public repos `public`,
  private repos `restricted`.
- `baseBranch` — the branch changesets are measured against
  (`main` across the project).
- `updateInternalDependencies` — `"patch"` (default) or `"minor"`:
  how hard a dependency's bump bumps its dependents.
- `ignore` — package-name globs excluded from versioning entirely
  (test fixtures, examples, private scratch packages). A package
  that exists in a workspace but must never release belongs here,
  named — not silently skipped at release time.
- `privatePackages` — `{ "version": ..., "tag": ... }`: whether
  private packages are versioned and tagged at all. Pocock's repo
  sets both `true` (his single package is private but still
  released to a marketplace). The project's schema-4 default config
  omits the field; a JS/TS workspace whose private packages ship
  (plugins, marketplace artefacts) sets it deliberately rather than
  discovering at release time that nothing was versioned.

Alongside `config.json`, `.changeset/README.md` is the convention
file the CLI generates explaining the directory to human readers;
keep it — it is how a new reader learns the directory is machinery,
not scratch.

## Applicability — the honest split

Changesets is **npm-workspace tooling**. `@changesets/cli` reads
`package.json` files, resolves an npm workspace graph, and edits
npm versions. That sets the boundary, and this skill does not blur
it:

- **JS/TS repos** (npm/pnpm/yarn workspaces, published npm
  packages, sites and tools with a `package.json`): the full
  mechanism is real — authoring, `status`, `version`, `publish`,
  the Version Packages PR. Use it as documented above.
- **Pure-Rust repos:** `@changesets/cli` does **not** version
  cargo crates — it cannot read a workspace's `Cargo.toml` graph
  and `changeset version` will not move a crate version. In these
  repos `.changeset/` is a **change-intent ledger**: the same file
  format, the crate's real package name in the front matter, the
  bump word read against the repo's register (above), and the
  message written to changelog standard. The collection's own release
  discipline consumes the ledger at release time — the crates
  publish route for libraries, the register rules for apps — and
  the human or pass cutting the release applies the declared bumps
  to `Cargo.toml` and the CHANGELOG as a reviewed change. Do not
  run `changeset version` in a Rust repo and report the release as
  done; nothing will have happened to any version that matters.
- **Mixed repos** (a Rust core with an npm surface, e.g. a node
  binding or an npm-shipped CLI wrapper): the CLI governs the npm
  packages; crates follow the ledger rule. One changeset file can
  carry both, one front-matter line per package, each name in its
  own ecosystem's spelling.

## Pocock's practice, and where the project differs

Matt Pocock's skills repo (github.com/mattpocock/skills) runs this
same convention on a single private package, and its `.changeset/`
is the worked example this skill was re-checked against on
2026-12-20 (full census: references/pocock-practice.md). The repo
carries no changeset-authoring skill of its own — the practice
lives in the directory, the config, and the CHANGELOG it produces.
What the project takes from it:

- **Descriptive filenames**, one per change (adopted above as the
  project rule, against the Astro source's random-name rule).
- **One entry per change, declared at the change.** His pending
  set at census: 51 entries for one package — the ledger is a
  queue of individually-described changes, not a per-release
  summary written afterwards.
- **Patch-dominant cadence.** 50 of the 51 pending entries are
  `patch`, 1 is `minor`: small behaviour changes to skills are
  patches; a minor is a genuinely new capability. Do not inflate.
- **The body credits people.** Entries name contributors
  ("Thanks to @mrpops2ko.") and the changelog generator preserves
  it. Where a project change embodies someone else's contribution
  or a task's work the user should see credited, say so in the
  body.
- **Reader-first bodies.** Present tense, what changed for the
  user of the package, the affected skill/API named — the same
  message discipline as the Writing section, confirmed at scale.

Where the project differs, the project governs: his config uses
`@changesets/changelog-github` (PR/contributor links) while the
project default config uses the plain `@changesets/cli/changelog`
generator — a repo whose release flow is GitHub-PR-based may adopt
the GitHub generator deliberately, as his does. His repo is one
private npm package under production SemVer; project repos span
three versioning registers (next section's rules, not his), and
project Rust repos consume the files as a ledger, which his
JS-only repo never has to.

## Project mechanics

- This skill is the one older project records cite as
  `local-changesets` (the rollout-era name, e.g. the qompass.ai
  `b260106` ledger commit and the night-school `.changeset/README.md`).
  That name is retired; the governing skill is this one, .
- Repo homes are the local mirrors: `~/<repo>` for
  Qompass AI repos. Work happens in the mirror; that tree
  is what gets verified against the remote.
- **Busy mirror — compose in a temporary worktree.** When the
  mirror's primary checkout is parked on another pass's branch
  (or carries that pass's dirty state), do not switch, stash, or
  clean it: compose the change in a temporary worktree of `main`
  (`git worktree add <scratch-dir> main`), commit and push from
  there, then remove the worktree (`git worktree remove`) once the
  landing is verified. The parked checkout is left byte-for-byte
  as found. (Route of the 2026-12-20 retroactive-entry cure: the
  qompass.ai mirror's checkout was parked on the registry pass's
  branch; the cure landed from a temporary `main` worktree,
  removed after.)
- Push discipline is the project's, unchanged by this skill:
  pushes go over SSH. Outside an authorization window,
  every push needs the user's confirmation
  naming the exact files — a changeset file is a file like any
  other. Diver is excluded from changeset rollout mechanics: its
  changes land in the live config first and move only on the
  user's "looks good, move it".
- A changeset rides with the change it describes, in the same
  commit series — never in a later "docs" sweep. The ledger's value
  is that intent and change are reviewed together.

## Guardrails

- Never land a user-visible change without its changeset entry; the landing check is a stop condition, not a reminder.
- Never amend another lane's pending entry or compose in a parked mirror checkout — use the temporary-worktree route and leave the parked checkout byte-for-byte as found.
- Never carry another repo's local policy (the source repo's package exemptions or bump blocks) into an project repo.
- Push discipline is the project's and is not loosened by this skill: outside an authorization window, a push needs the user's confirmation naming the exact files.
## Companions

- `an external guide` — the the workstation cargo route a Rust repo's
  ledger entries are applied through at release time.
- `an external guide` / the GitHub connectors — repo and PR plumbing
  for the Version Packages flow on the JS side.
## Outputs

- Artefact: one markdown changeset per change in the repo's `.changeset/` directory, naming the packages touched, the bump each deserves, and the user-facing message — riding in the same commit series as the change it describes.
- Verification: the landing check on the record (a changeset owed, present, and matching the change's packages and bumps) and, in JS/TS repos, the version-packages flow output that consumed it.
- Failure output: the landing-check finding naming the change that lacks its entry, or the entry whose bump or message does not match the change, reported before landing.
