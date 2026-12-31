# Skill Card: game-publish-website

## Description: Publish an project game by direct distribution: a verified desktop build on the qompass.ai download page and attached to a GitHub Release. Use when asked to publish, release, or check direct-download readiness for an project game for Windows or desktop. Read game-publish-core first for the field sheet and the agent/user split.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: Apache-2.0

## Use Case: Run the direct-distribution channel: package and CRC-verify the desktop build, hold publication until the user's first-run check, then deploy the download page and attach the identical artefact to a GitHub Release.

## Requirements / Dependencies:

- The companion core skill `game-publish-core` (field sheet, split, record shape)
- Primo access via `~/workspace/bin/primo-ssh` for release work on project games
- references/ in this skill (venue documentation and tool mapping)

**Requires API Key or External Credential:** No (credentials, keys, and store accounts are user-only on every channel)

**Credential Type(s):** [None identified for agent use]

## Known Risks and Mitigations:

**Risk:** A packaged-but-unproven build is presented as released

**Mitigation:** The workflow holds publication until the user's first-run check on a real Windows machine and records the build as packaged-unproven until then.

**Risk:** The page and the GitHub Release carry different bytes

**Mitigation:** Both must carry the identical artefact under the same version name, proven by matching SHA-256.

**Risk:** SmartScreen friction is misread as a defect

**Mitigation:** The skill names the unsigned-executable warning and its expected click-through as normal friction.

## Reference(s):

- references/ in this skill
