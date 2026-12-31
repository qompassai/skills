# Skill Card: game-publish-fdroid

## Description: Publish an project game to F-Droid: FLOSS eligibility, the fdroiddata recipe, from-source build proof, and the signing choice. Use when asked to publish, submit, or check F-Droid readiness for an project game. Generic F-Droid mechanics live in release-fdroid-publish; read game-publish-core first for the field sheet and the agent/user split.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: Apache-2.0

## Use Case: Run or check an project game's F-Droid route: eligibility census, recipe authorship, a real fdroid build on the final recipe text, and the user's merge request.

## Requirements / Dependencies:

- The companion core skill `game-publish-core` (field sheet, split, record shape)
- Primo access via `~/workspace/bin/primo-ssh` for release work on project games
- references/ in this skill (venue documentation and tool mapping)

**Requires API Key or External Credential:** No (credentials, keys, and store accounts are user-only on every channel)

**Credential Type(s):** [None identified for agent use]

## Known Risks and Mitigations:

**Risk:** A non-FLOSS dependency slips into the shipped flavour

**Mitigation:** The eligibility pass censuses dependencies and stops the channel, named, on any forbidden SDK (Play Services, Firebase, Crashlytics, proprietary ad/tracking).

**Risk:** The Light Show channel split is broken by a tempting pin bump

**Mitigation:** The worked example fixes the recipe pin at or before the last plaintext commit and bars giving F-Droid the production answer key.

**Risk:** Lint is mistaken for build proof

**Mitigation:** The workflow requires a completed fdroid build on the final submitted recipe text; only that is proof.

## Reference(s):

- references/ in this skill
