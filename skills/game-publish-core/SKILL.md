---
name: game-publish-core
description: "Shared core for publishing an project game: the interactive field sheet every channel needs, artifact-level verification, the agent/user split, and the release record shape. Use first when asked to publish, release, ship, or check release readiness for any project game on any channel; the per-channel skills (game-publish-google-play, game-publish-fdroid, game-publish-website) build on this core."
compatibility: Requires an estate game release artefact with named provenance (commit, build command, byte size, SHA-256) and Owner-held channel accounts and signing keys; fees, signing, and submissions are Owner acts the environment must route to the Owner.
metadata:
---

# Game Publish — Core

## Purpose

Every project game release, on every channel, needs the same field sheet,
the same verification discipline, and the same split between what an agent
may do and what only the user may do. This skill is that shared core.
Channel mechanics live in the per-channel skills; this core never
duplicates them.

## The field sheet (interactive fields)

A publish run starts by filling these fields. A field with no value is a
named gap in the release record, never a guess.

| Field | Meaning | Filled by |
| --- | --- | --- |
| `title` | Store-facing game title | user |
| `package_id` | Application ID / bundle identifier | user (first release), then fixed |
| `version_name` / `version_code` | Release version; code strictly increases per upload on every channel that tracks it | Agent proposes, user confirms |
| `artefact` | The exact build artefact (path, byte size, SHA-256) | Agent measures |
| `listing_copy` | Title, short and full descriptions, per locale | user approves text |
| `image_set` | Icon, feature graphic, screenshots (per channel spec) | user approves |
| `ratings_answers` | Content-rating questionnaire answers | user |
| `data_answers` | Data-safety / privacy answers, proven from the build | Agent drafts from evidence, user submits |
| `price` | Free, or price per channel | user |
| `signing_state` | Which key signs this channel's artefact, and where the channel stands on enrollment | user |
| `channels` | The channel set for this release | user |

## Verification discipline

1. **Verify from the artefact, never from config.** A build file declaring
   a target SDK, version, or permission set proves nothing until the
   produced artefact is read back (manifest dump, archive listing,
   checksum). Config is a claim; the artefact is the evidence.
2. **An artefact without provenance is not evidence.** Name the commit,
   the build command, the byte size, and the SHA-256 for every artefact a
   release record cites. Refuse stray artefacts whose origin cannot be
   named.
3. **Record numbers at the tree you ship.** Test-suite counts, alignment
   checks, and lint verdicts count only when run on the exact tree or
   artefact being released.
4. **Deadlines are part of the build spec.** Store policy dates (target
   API floors, page-size enforcement, fee changes) are rechecked against
   the store's own current documentation at each release — policy moves,
   and a previous release's dates are not this release's dates.

## The agent / user split

Agents prepare and verify. The user decides, pays, signs, and submits.

| Step class | Agent | user |
| --- | --- | --- |
| Build, artefact read-back, checksums, lint | yes | |
| Listing copy and form values, drafted from evidence | drafts | approves |
| Any fee, subscription, or paid listing | never | **OWNER ACT** |
| Account creation, identity verification, tax forms | never | **OWNER ACT** |
| Keystore creation, signing, key handling | never | **OWNER ACT** |
| Store-console submissions and uploads on the user's account | never | **OWNER ACT** |
| Merge-request submission under the user's forge account | prepares the branch | **OWNER ACT** |

A step marked **OWNER ACT** in any channel skill is executed by the user
personally. An agent that reaches one stops, records it as the open gate,
and reports — it does not route around it, delegate it, or describe it as
done.

## Release record shape

A publish run reports, per channel: release commit SHA; artefact path,
byte size, SHA-256, and read-back values; the checks run on the shipped
tree with their counts; the field sheet as filled; which user gates
remain open, named one by one. A channel with no completed publish run is
reported as ready-unpublished, never as published.

## Operating rules

1. No spend by agents, ever: every billable step in every channel skill
   is an **OWNER ACT** field, not an agent step.
2. No account identifiers, keystore paths, or credential-store paths in
   any skill text or release record. Refer to "the user's developer
   account" and "the project password store" generically.
3. Channel-specific traps live in the channel skills; when a channel
   skill and this core disagree, the channel skill wins for its channel
   and the disagreement is reported.

## Outputs

- Artefacts: the release record per channel — release commit SHA;
  artefact path, byte size, SHA-256, and read-back values; the checks
  run on the shipped tree with their counts; the field sheet as
  filled, with unfilled fields named as gaps; and the user gates
  still open, named one by one.
- Homes: the release record lands with the game's release
  documentation in its repo; channel-specific records follow the
  channel skill's own output contract.
- Formats: one record per channel in the release record shape above;
  artefact identity always as path plus byte size plus SHA-256,
  never a bare filename.
- Verification: every value in the record was read back from the
  shipped artefact or the shipped tree (manifest dump, archive
  listing, checksum, suite counts on that tree), never copied from
  build config.
- Failure output: a channel with no completed publish run is reported
  ready-unpublished, never as published; a step that is an user act
  is reported as the open gate, never as done.
