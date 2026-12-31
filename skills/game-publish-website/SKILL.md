---
name: game-publish-website
description: "Publish an project game by direct distribution: a verified desktop build on the qompass.ai download page and attached to a GitHub Release. Use when asked to publish, release, or check direct-download readiness for an project game for Windows or desktop. Read game-publish-core first for the field sheet and the agent/user split."
compatibility: Requires a desktop build artefact (zip) verifiable from Linux (CRC and SHA-256), the estate site deploy route for qompass.ai, and a real Windows machine for the Owner's first-run check before publication.
metadata:
---

# Game Publish — Website (direct distribution)

## Purpose

The channel with no store in the middle: the game's own download page
on qompass.ai, and the same artefact attached to a GitHub Release.
There is no review and no gatekeeper — which makes the project's own
verification the whole of the quality bar.

## Interactive fields (beyond the core sheet)

| Field | Notes |
| --- | --- |
| `artefact` | the desktop package (zip), byte size + SHA-256 measured by the agent |
| `download_copy` | the download page's title, short description, and system requirements |
| `release_notes` | per-version notes, shared with the GitHub Release body |
| `first_run_state` | whether the user's first-run check (below) has happened for this build |

Billable steps on this channel: none per release. The domain and site
hosting are standing project infrastructure, not a per-release spend.
Code signing for desktop builds is a paid certificate decision — if
ever taken, it is an **OWNER ACT** and a separate ruling, never a step
an agent performs inside a release.

## Workflow

1. **Package and verify (agent):** build the desktop package; verify
   the archive mechanically (CRC/structure check over the whole zip)
   and record byte size + SHA-256. CRC verification is all an agent can
   prove about a desktop build from Linux — say exactly that in the
   release record.
2. **First run (user-only):** the user runs the build on a real
   Windows machine: unzip, launch, reach gameplay with audio. An
   unsigned executable triggers SmartScreen — "More info → Run anyway"
   is expected friction, not a defect. Until this run happens the
   channel is packaged-unproven, and the record says so.
3. **Publish the page (agent, after step 2):** update the download page
   through the project site route (broadside: build, verify, deploy —
   see the companion skill) with `download_copy`, the artefact, and its
   checksum printed on the page so a downloader can verify their copy.
4. **GitHub Release (agent):** attach the identical artefact (same
   SHA-256) to a release on the game's repo, with `release_notes` as
   the body. The page and the release must never carry different bytes
   under the same version name.

## Worked example — Light Show

- Windows package of record: CRC-verified zip, 198,161,593 bytes
  (2026-10-07 artefact). The first-run check on a real Windows machine
  is still the open gate for this channel; the zip is
  packaged-unproven until it happens.
- The game's privacy page already lives on the same site
  (qompass.ai/privacy) — the download page follows the same deploy
  route and the same verify-before-deploy discipline.

## Output contract

Per `game-publish-core`: artefact byte size + SHA-256 and the CRC
verdict; the first-run state stated honestly; the deployed page URL and
the release URL once published; the user gates still open, named.

## Guardrails

- Preconditions: `game-publish-core` has been read and the core field
  sheet filled or its gaps named; the desktop artefact is packaged
  and CRC- and SHA-256-verified before any page work.
- Forbidden: publishing before the user's first-run check on a real
  Windows machine; carrying different bytes under the same version
  name on the page and the GitHub Release; buying a code-signing
  certificate or treating signing as an agent step inside a release;
  claiming more verification than CRC and checksum from Linux.
- Stop conditions: the first-run check has not happened (the channel
  stands packaged-unproven), or the page artefact and the release
  artefact differ in SHA-256 — publication stops with the state
  named.
- user-escalation acts: the first-run check is the user's; a
  code-signing certificate is a paid user decision taken as a
  separate ruling, never inside a release.
