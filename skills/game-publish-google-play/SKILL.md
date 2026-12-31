---
name: game-publish-google-play
description: "Publish an project game to Google Play: build and artefact verification, signing split, Play Console forms, the closed-test rule for newer personal accounts, and the target-API floor. Use when asked to publish, release, ship, or check Play readiness for an project game. Read game-publish-core first for the field sheet and the agent/user split."
compatibility: Requires an Android release build (AAB) with bundletool or aapt2 and readelf available for artefact read-back, Java 17 for the Gradle step on primo, and the Owner's Play Console developer account for signing, enrollment, and submission.
metadata:
---

# Game Publish — Google Play

## Purpose

Ship an project game to Google Play without re-learning the lessons the
first project release already paid for. The shared field sheet, the
verification discipline, and the agent/user split live in
`game-publish-core`; this skill carries the Play-specific route and one
worked example (Light Show, `ai.qompass.lightshow`, release-ready but not
yet published — never describe it as published).

## Fixed facts (verified from Google's own documentation, 2026-12-31)

- Developer account registration is a **US$25 one-time fee** — **OWNER
  ACT** (payment is the user's). Sources:
  support.google.com/googleplay/android-developer/answer/6112435.
- Identity verification must complete before apps can be submitted;
  personal accounts verify with a government identity document, and new
  personal accounts also verify access to a real Android device via the
  Play Console app — **OWNER ACT**. Source: answer/10841920.
- Personal accounts created after 2023-11-13 must run a **closed test
  with at least 12 testers opted in continuously for at least 14 days**,
  then apply for production access. Plan on it applying unless the app's
  dashboard shows no requirement card. Source: answer/14151465.
- New apps and updates must **target API 36 or higher** (rule in force
  from 2026-08-31). Source: answer/11926878.
- **Play App Signing enrollment is mandatory** for new apps; the user
  enrolls at first upload — **OWNER ACT**. Source:
  developer.android.com/studio/publish/upload-bundle.
- Every app completes the **IARC content-rating questionnaire**, a
  **target-audience declaration**, and the **Data safety form** (required
  even when the app collects no data; a privacy-policy link is part of
  it). Agents draft the values from build evidence; the user submits —
  **OWNER ACT**. Sources: answers 9859655, 10787469.

Recheck every fact above against the live answers at each release;
store policy moves.

## Interactive fields (beyond the core sheet)

| Field | Notes |
| --- | --- |
| `play_track_plan` | internal → closed → production sequence for this release |
| `tester_set` | opted-in tester accounts for the closed test (12 minimum where the rule applies; recruit above the minimum — a dropout restarts that tester's clock) |
| `data_safety_answers` | proven from the build's manifest and SDK census, never from intention |
| `iarc_answers` | questionnaire answers for the rating |
| `audience_declaration` | target age groups; children in scope pulls in the Families policy |
| `privacy_policy_url` | must be live before the Data safety form can close |

Billable steps on this channel: the US$25 registration (once per
account) — **OWNER ACT**. No other Play step carries a fee.

## Workflow

### 0. Freeze and prove the artefact (agent)

1. Build the release bundle (AAB) from the release tree.
2. **Verify from the artefact, never from config.** Read the produced
   AAB back (`bundletool dump manifest` or `aapt2 dump badging`):
   targetSdk and compileSdk at the current floor, minSdk as intended,
   versionCode/versionName as intended, permission set as expected.
3. **16 KB page size:** every `.so` in the bundle, every ABI, must show
   LOAD-segment alignment `0x4000` under `readelf -lW`. Play enforces
   this; an unaligned build cannot ship.
4. The bundle comes out **unsigned on purpose** where the project build is
   shaped that way — signing is the user's act (step 1). Record the
   artefact's byte size and SHA-256 in the release record.

### 1. Signing (user-only)

The user creates and holds the upload keystore, signs, and enrolls in
Play App Signing at first upload. Agents never run keystore tooling for
real, never handle the upload key or its passwords, and never submit
Console forms. Upload-key loss is recoverable through the Console;
signing-key loss is not — the user keeps an offline backup.

### 2. Console sitting (user-only, values prepared by the agent)

One sitting covers: app creation; the listing pasted from the fastlane
tree; the privacy-policy URL; Data safety, content rating, target
audience, ads, and app-access declarations (values drafted from the
build); the developer-verification / package-registration check for the
package; first upload to the internal track as a smoke test; Play App
Signing enrollment. Whether the closed-test rule binds this account is
read from the app's dashboard in this sitting — that card, not an
assumption, decides step 3.

### 3. Closed test, then production

Where the rule applies: 12+ testers opted in for 14 consecutive days,
then apply for production from the dashboard (review takes days; plan
for it). Production release follows approval.

## Worked example — Light Show (traps already paid for)

- **JAVA_HOME trap:** the Gradle step needs Java 17
  (`JAVA_HOME=/usr/lib/jvm/java-17-openjdk` on primo); the host default
  Java is newer and kills the Gradle/AGP combination in use. Export it
  before any Gradle invocation.
- **cargo-ndk platform trap:** cargo-ndk defaults to platform 21, whose
  sysroot lacks libraries the game's minSdk (26) needs; the build script
  pins the platform to minSdk. Keep the pin.
- **cargo-apk config trap:** SDK values must live in the nested
  `[package.metadata.android.sdk]` table; flat keys are silently ignored.
- **Listing images:** screenshots and the feature graphic must be JPEG
  or 24-bit PNG with **no alpha channel** (IHDR color type 2, bit depth
  8) — an RGBA file whose alpha is uniformly opaque still fails. The
  icon is the exception (32-bit PNG with alpha). Read headers; do not
  trust extensions.
- **State of record:** signed bundle built (234,554,686 bytes, SHA-256
  `2bd27c5a2cce0b4b8f151a90fdc142105cf800c3e33f68793925c7541707da43`,
  from the release commit), privacy page live, nothing published yet;
  the open gates are the Console sitting, the closed-test clock, and
  package registration — all user-side.
- The in-repo publication scripts and the per-gate audit live with the
  game's repo and goal records; this skill is the route, those are the
  title's evidence.

## Output contract

Per `game-publish-core`: commit SHA; AAB path, byte size, SHA-256, and
manifest read-back values; per-ABI alignment results; suite counts on
the shipped tree; the user gates still open, named one by one.

## Guardrails

- Preconditions: `game-publish-core` has been read and the core field
  sheet filled or its gaps named; the release AAB is built from the
  release tree before any readiness claim.
- Forbidden: treating Gradle or build config as proof of target API,
  version, or permissions; running keystore tooling for real or
  handling the upload key or its passwords; submitting any Play
  Console form; describing a release-ready game as published (Light
  Show is release-ready, not published).
- Stop conditions: the AAB read-back disagrees with the intended
  targetSdk, version, or permission set, or any native library fails
  the 16 KB alignment check — the release stops at that defect with
  it named.
- user-escalation acts: the US$25 registration fee, identity
  verification, keystore creation and signing, Play App Signing
  enrollment, and every Console submission are **OWNER ACT** steps;
  the closed-test requirement is read from the app's dashboard,
  never assumed away.
