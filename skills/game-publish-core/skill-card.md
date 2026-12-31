# Skill Card: game-publish-core

## Description: Shared core for publishing an project game: the interactive field sheet every channel needs, artifact-level verification, the agent/user split, and the release record shape. Use first when asked to publish, release, ship, or check release readiness for any project game on any channel; the per-channel skills (game-publish-google-play, game-publish-fdroid, game-publish-website) build on this core.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: Apache-2.0

## Use Case: Start or audit any project game release: fill the field sheet, apply the verification discipline and the agent/user split, and produce the release record the channel skills consume.

## Requirements / Dependencies:

- The companion core skill `game-publish-core` (field sheet, split, record shape)
- Primo access via `~/workspace/bin/primo-ssh` for release work on project games
- references/ in this skill (venue documentation and tool mapping)

**Requires API Key or External Credential:** No (credentials, keys, and store accounts are user-only on every channel)

**Credential Type(s):** [None identified for agent use]

## Known Risks and Mitigations:

**Risk:** An agent performs a billable or account step

**Mitigation:** The split table marks every fee, account, identity, signing, and submission step as an OWNER ACT; an agent reaching one stops, records it as the open gate, and reports.

**Risk:** Config values are trusted as release evidence

**Mitigation:** Rule 1 of the verification discipline: verify from the artefact, never from config; an artefact without provenance is not evidence.

**Risk:** Account identifiers or credential paths leak into skill or record text

**Mitigation:** Operating rule 2 bars account identifiers, keystore paths, and credential-store paths from all family texts; references stay generic.

## Reference(s):

- references/ in this skill
