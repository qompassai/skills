# Light Show — gate map and release evidence

Companion to `../SKILL.md`. Gate IDs and requirement text come from the
authoritative audit (`~/workspace/goals/publish-light-show-on-google-play-f-droid-and-windows/files/light-show-publish-gate-audit.md`,
audit dated 2026-10-13, updated in place; first audited 2026-10-11).
**Programme state: release-ready-unpublished** — bundle built and signed,
privacy page live, app published on no channel. Scoreboard: Play 7 PASS /
7 ACTION-REQUIRED, F-Droid 3 PASS / 2 ACTION-REQUIRED, Windows 1 PASS /
1 ACTION-REQUIRED. Where older freeze-era evidence disagrees with the
2026-10-13 audit, the audit wins. Re-verify live state before relying on
any status — this file is a map, not a monitor.

**Tree caveats (verified live on primo, 2026-12-19):** the mirror
(`~/.GH/Qompass/LightShow`, HEAD `6dbbaac8`) working tree is dirty with
26 entries of uncommitted art/screenshot work, and the in-tree `TODO.md`
is headed "updated 2026-09-30" — stale against this audit (it predates
the API-36 freeze, the channel-split correction, and gates P14/F3) and
is NOT the publication tracker of record.

## Proven from the artifact (0.1.0, audit 2026-10-13)

- Release commit: `origin/main` c389834 (the earlier freeze tree —
  `422d4b64…` landed as `90eb806…`, AAB 199,770,809 bytes unsigned — is
  superseded by the signed bundle below).
- Signed AAB: 234,554,686 bytes, SHA-256
  `2bd27c5a2cce0b4b8f151a90fdc142105cf800c3e33f68793925c7541707da43`,
  signed with the upload keystore (P5). bundletool manifest read-back:
  targetSdk 36, compileSdk 36, minSdk 26, versionCode 1 / versionName 0.1.0.
- Page size: all three `liblight_show.so` (arm64-v8a, x86_64, armeabi-v7a)
  show LOAD align `0x4000`; link arg `-Wl,-z,max-page-size=16384` in
  `.cargo/config.toml`.
- Suite on the freeze tree: 806 passed / 0 failed.
- F-Droid proof build at the plaintext pin
  `4e1711da1a3eb87f84f708f39a8319a5f28f90f9`: APK 191,685,382 bytes, SHA-256
  `a0e61e19225d74486cd5be78620241518a1b2f1b9e165c17239b3083f652840f`,
  versionCode 16777472, target/compile 36; `fdroid lint` PASS;
  publish-check READY. (Proof used a local-only `Repo: file://` override;
  the pin is public so the farm path is unaffected.)
- Privacy policy live at https://qompass.ai/privacy (footer-linked,
  click-tested): collects/shares nothing, no account, no analytics/ads SDKs,
  fully offline, progress on-device only.

## Gate map

| Gate | Requirement | Status after freeze |
| --- | --- | --- |
| P1 | Target API 36, read from the artifact | **PASS** — read-back above. Fallback if a future build slips: one-time extension to Nov 1, 2026 via Play Console → Policy status |
| P2 | 16 KB page sizes, every 64-bit `.so` LOAD align 0x4000 | **PASS** — all ABIs verified. Hardens Feb 1, 2027: updates without it cannot release |
| P3 | Developer identity verification | **ACTION-REQUIRED (Owner's Console)** — account known: Personal, developer ID 7351560589446098345, name phaedrusflow, owner map@qompass.ai, emails/phone verified; the government-ID verification outcome is NOT on record. Also: invite the service account `ontrack-fastlane@quiet-maxim-493722-a0.iam.gserviceaccount.com` as release-manager on the app, `tbr-play-console.md` §1 |
| P4 | Closed test 12 testers × 14 consecutive days | **ACTION-REQUIRED (plan as if it applies)** — account is Personal; creation date unread, but first recorded events (April 2026) point to 2026, inside the post-2023-11-13 rule. Aim 15+ testers; dropout restarts that tester's clock; then production application (~7-day review). The app dashboard's requirement card is the decisive check |
| P5 | Signing + Play App Signing enrollment | **Signing DONE (2026-10-13)** — keystore at `~/.local/share/keystores/light-show/google-play-upload.jks`, cert CN=Qompass AI, SHA-256 fingerprint `43:75:B6:99:…:FC:71:34:50`; signed AAB above. Remaining (Owner-only): Play App Signing enrollment at first upload + offline-backup confirmation of the `.jks` |
| P6 | Data safety form | Values proven by build: zero permissions, offline, no SDKs → "No data collected / No data shared". **the Owner submits** |
| P7 | Privacy policy URL | **PASS** — live at qompass.ai/privacy (was ACTION-REQUIRED in the audit; closed 2026-10-12) |
| P8 | IARC content rating questionnaire | **the Owner's Console** — educational fiber-optics puzzle game; expect Everyone |
| P9 | Target audience declaration | **the Owner's Console** |
| P10 | Ads declaration | PASS — no ads SDK; answer "No ads" in the same Console pass |
| P11 | App access declaration | PASS — no accounts/login; "unrestricted" |
| P12 | Health/finance/gov/news declarations | PASS (n/a) — all "No" |
| P13 | Store listing content | PASS — `fastlane/metadata/android/en-US/` complete (title, descriptions, 512 icon, feature graphic, **eight** phone screenshots, changelogs for versionCodes 1 and 16777472); values transcribed in `tbr-play-console.md` §3. Housekeeping: screenshots 04–08 (and modified 01–03) are uncommitted in the primo mirror's dirty tree — commit before relying on repo copies |
| P14 | Package registration (Android developer verification) | **ACTION-REQUIRED (Owner's Console)** — new gate since the October set, effective 2026-09-30. Nothing published yet, so registration is not automatic; confirm `ai.qompass.lightshow` shows Registered in the Identity area during the Console sitting (and after first upload) |
| F1 | FOSS license | PASS — Apache-2.0, recipe declares `License: Apache-2.0` |
| F2 | Fully free build | PASS — no Play Services/Firebase/analytics; free toolchain (prebuilt rustup acceptable per F-Droid policy) |
| F3 | Full `fdroid build` validation | **ACTION-REQUIRED (recipe defect — one line)** — a proof build at the plaintext pin completed 2026-10-12 (see proof above), but every recipe copy on disk again carries the literal `<redacted>` placeholder on the keystore-password line, which kills the build. Fix that line in the submitted recipe, then re-run lint + full `fdroid build` on the final text; only that is proof. Pin must stay ≤ `4e1711da` — channel split, `docs/FDROID.md` |
| F4 | Store metadata | PASS — same fastlane tree serves both stores (at the pinned commit the tree carries the first three screenshots; newer ones join at the next tagged release) |
| F5 | fdroiddata merge request | **ACTION-REQUIRED (the Owner's step)** — GitLab fork/MR after F3 passes on the final recipe text; then F-Droid builds, signs, publishes on its own cycle (24–48h after merge is typical per fdroid-publish) |
| W1 | Windows package exists | PASS — CRC-verified zip, 198,161,593 bytes (2026-10-07 artifact) |
| W2 | First run on real Windows | **Owner-only** — unsigned exe; SmartScreen → More info → Run anyway is expected |

## Ordered publish sequence (condensed from the audit)

0. **Freeze — DONE (2026-10-13)**: build → artifact read-back (P1) →
   alignment (P2) → signed bundle (P5 signing). Unlocks everything.
1. **Account facts** (the Owner, one Console sitting): read the P3
   identity-verification status. Unlocks certainty on P3 and, with
   step 2's app creation, the answer on P4.
2. **Console setup** (the Owner, values prepared): app creation, listing
   (P13), privacy URL (P7), App content forms (P6/P8/P9/P10/P11/P12),
   service-account invite (P3), P14 registration check, first upload
   (internal track smoke first) + Play App Signing enrollment (P5).
3. **Closed test** (plan on it existing): 12+ testers, 14 consecutive
   days, apply for production. Skipped only if step 2's dashboard shows
   no requirement card.
4. **Production release.**
- **Parallel A — F-Droid**: independent of Play; fix the F3 placeholder
  line, re-run lint + full build on the final recipe text → MR (F5).
- **Parallel B — Windows**: independent; W2 whenever the Owner is at the machine;
  attach the zip to a GitHub Release once it runs clean.
