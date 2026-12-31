---
name: game-publish-fdroid
description: "Publish an project game to F-Droid: FLOSS eligibility, the fdroiddata recipe, from-source build proof, and the signing choice. Use when asked to publish, submit, or check F-Droid readiness for an project game. Generic F-Droid mechanics live in release-fdroid-publish; read game-publish-core first for the field sheet and the agent/user split."
compatibility: Requires a public FLOSS source repo at a pinned commit, a fdroiddata checkout, and the fdroid build tooling (fdroid build plus keytool) on the working host; the merge-request submission runs under the Owner's forge account.
metadata:
---

# Game Publish — F-Droid

## Purpose

Ship an project game through F-Droid, the from-source store. The generic
process (eligibility in depth, recipe fields, merge-request mechanics)
lives in `release-fdroid-publish`; this skill carries the game-specific
route and one worked example (Light Show), including the channel split
that shapes everything about its F-Droid build.

## Fixed facts (verified from F-Droid's own documentation, 2026-12-31)

- Every app in the repository must be **FLOSS** (e.g. GPL or Apache
  licensed), verified by source inspection and by building from the
  published source.
- **Proprietary tracking, advertising, and analytics libraries are
  strictly forbidden** — Google Play Services, Firebase, Crashlytics,
  and proprietary ad/tracking SDKs among them. A FLOSS alternative or a
  build flavour without those dependencies is required.
- The build must run on a **100% FLOSS toolchain**; binary dependencies
  must come from source compilation or trusted repositories.
- Submission is a **merge request to the fdroiddata repository** adding
  `metadata/<application-id>.yml`; listing metadata lives in the game's
  own repo in the fastlane (or Triple-T) layout and is pulled from there.
- **Signing choice:** by default F-Droid signs with a per-app key it
  generates. With a **reproducible build**, F-Droid verifies its build
  matches the developer's byte-for-byte and publishes the
  developer-signed APK instead — decide before first inclusion, because
  Android does not allow updates under a different signing key.
- F-Droid's documentation states no submission fee; this skill asserts
  no fee claim either way.

Sources: f-droid.org/docs/Inclusion_Policy,
f-droid.org/docs/Submitting_to_F-Droid_Quick_Start_Guide,
f-droid.org/docs/FAQ_-_App_Developers. Recheck at each release.

## Interactive fields (beyond the core sheet)

| Field | Notes |
| --- | --- |
| `source_repo` + `pin` | public repo and the exact commit the recipe builds |
| `recipe` | the fdroiddata YAML for this package |
| `signing_route` | F-Droid key (default) or reproducible build with the developer's key |
| `flavour` | the FLOSS build flavour, if the game has non-free variants elsewhere |

Billable steps on this channel: none documented. The merge-request
submission itself is the user's forge-account act — **OWNER ACT**
(not billable, still user-only).

## Workflow

1. **Eligibility pass (agent):** licence is FLOSS; the dependency census
   shows no forbidden SDKs in the shipped flavour; the toolchain is
   FLOSS end to end. Any failure stops the channel, named.
2. **Recipe (agent):** write or update `metadata/<application-id>.yml`
   in a fdroiddata checkout; keep a reference copy with the game repo.
   Read the versionCode back from the built artefact on every version
   bump — never copy another channel's versionCode.
3. **Build proof (agent):** run the pre-flight checks, then a real
   `fdroid build <application-id>` on the final recipe text. Only a
   completed build is proof — lint passing is not.
4. **Submission (user):** the user submits the merge request from
   their forge account — **OWNER ACT**. F-Droid then builds, signs per
   the chosen route, and publishes on its own cycle.

## Worked example — Light Show (the channel split)

Play and website builds of Light Show inject a production answer key at
build time, because shipped level data carries keyed answer tags.
**F-Droid cannot hold that key**, so the recipe pins at or before the
last plaintext commit (`4e1711da1a3eb87f84f708f39a8319a5f28f90f9`) —
never the Play release commit, however tempting one pin for both
channels looks. A keyless build of the tagged tree fails closed: its
keyed levels are unpassable by design. Never "fix" the split by giving
F-Droid the key.

Recipe defects that already cost failed builds (check first when a
build fails):

1. A `keytool -dname` value whose quoting is not escaped for the
   recipe's shell.
2. Placeholder text baked into an executable line by a redaction pass —
   the shell parsed it as redirections and the build died. **Lesson:
   grep any file a redaction pass touched before trusting it;
   placeholder text in an executable file is a live bug.**
3. An `output:` path pointing at a module directory when the builder
   writes to the workspace-root target directory.
4. A stale ephemeral keystore left in the temp directory, failing the
   keytool step on local reruns — delete it first.

Local-mode gotcha: fetching the repo in fdroid local mode can mangle
the remote URL; a `Repo: file://…` override is for local proof runs
only and never ships in the submitted recipe.

State of record: a from-source proof build at the plaintext pin
completed (APK 191,685,382 bytes, versionCode 16777472, target/compile
36; lint passed). The recipe copies on disk were later found carrying
the defect-2 placeholder again, so the channel stands at: fix the
submitted recipe text, re-run lint plus a full build on that exact
text, then the user's merge request.

## Output contract

Per `game-publish-core`: the pin used; the recipe text as submitted;
the `fdroid build` verdict on that exact text (or why it has not run);
the signing route chosen; the user gates still open, named.

## Guardrails

- Preconditions: `game-publish-core` has been read and the core field
  sheet filled or its gaps named; the game's licence and dependency
  census are in hand before any recipe work.
- Forbidden: shipping a flavour carrying proprietary tracking,
  advertising, or analytics SDKs; pinning a commit past the channel
  split (for Light Show, never the Play release commit, and never
  giving F-Droid the production answer key); treating lint passing as
  build proof; shipping a local-mode `Repo:` override in the
  submitted recipe.
- Stop conditions: the eligibility pass fails (non-FLOSS licence,
  forbidden SDK, non-FLOSS toolchain), or the final recipe text has
  not passed a real `fdroid build` — the channel stops there with the
  defect named.
- user-escalation acts: the merge-request submission under the
  user's forge account is an **OWNER ACT**; the signing-route choice
  (F-Droid key or reproducible build) is decided before first
  inclusion and is the user's call where it is not already on
  record.
