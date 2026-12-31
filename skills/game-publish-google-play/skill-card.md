# Skill Card: game-publish-google-play

## Description: Publish an project game to Google Play: build and artefact verification, signing split, Play Console forms, the closed-test rule for newer personal accounts, and the target-API floor. Use when asked to publish, release, ship, or check Play readiness for an project game. Read game-publish-core first for the field sheet and the agent/user split.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: Apache-2.0

## Use Case: Run or check a Google Play release for an project game: prove the AAB from the artefact, prepare the Console values, and keep signing, enrollment, fees, and submissions as user acts.

## Requirements / Dependencies:

- The companion core skill `game-publish-core` (field sheet, split, record shape)
- Primo access via `~/workspace/bin/primo-ssh` for release work on project games
- references/ in this skill (venue documentation and tool mapping)

**Requires API Key or External Credential:** No (credentials, keys, and store accounts are user-only on every channel)

**Credential Type(s):** [None identified for agent use]

## Known Risks and Mitigations:

**Risk:** An unaligned or under-targeted build is submitted

**Mitigation:** Step 0 reads the AAB back and checks every .so for 0x4000 LOAD alignment and the API-36 floor before anything is called ready.

**Risk:** The closed-test rule is assumed away

**Mitigation:** The skill plans on the 12-tester / 14-day rule applying and names the app dashboard's requirement card as the decisive check.

**Risk:** An agent signs or submits

**Mitigation:** Signing, Play App Signing enrollment, the US$25 fee, identity verification, and Console submissions are marked OWNER ACT throughout.

## Reference(s):

- references/ in this skill
