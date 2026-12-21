# References — ontrack-release-publish

Live artefacts , read on the workstation via read-only `the workstation-ssh`
commands during the GQ-05 refresh, 2026-12-19. The repo is the authority;
this skill is an index into it.

## Repo (the workstation mirror `~/ontrack`, HEAD `2d55b94`, 2026-12-15)

- `TODO.md` — open-items tracker for store publication (2026-09-29,
  updated through 2026-09-30). States the runbooks below are accurate
  except where TODO notes otherwise; TODO wins on status. Records:
  F-Droid recipe dry-run twice on 2026-09-30 (`DRYRUN_EXIT=0`,
  `DRYRUN2_EXIT=0`, byte-identical APK size, fdroid-publish-check 5/5
  PASS); two phone screenshots captured 2026-09-29 (Play minimum met);
  still open — the fdroiddata MR and the signed AAB (user keystore
  MISSING).
- `docs/PLAY_STORE.md` — build/sign runbook (§1 toolchain, §2 keystore).
- `docs/SUBMISSION_CHECKLIST_PLAY_STORE.md` — Play checklist. Note: its
  screenshot line ("only one exists") is stale against TODO.md.
- `docs/SUBMISSION_CHECKLIST_FDROID.md` — F-Droid checklist.
- `docs/PRIVACY_POLICY.md` — privacy policy text; the hosted copy at
  `https://qompass.ai/ontrack/privacy` must match it before submission.
- `fdroiddata/ai.qompass.ontrack.yml` — the recipe: versionName 2.0.0 /
  versionCode 201, commit
  `20e91fa0fb4061459644254306c97e99c31aa1ce`, `ndk: 28.0.12674087`,
  NonFreeNet anti-feature, `UpdateCheckMode: Tags`, no `subdir:`.
- `crates/ontrack-mobile/android/app/build.gradle.kts` — versionCode 201
  (literal), versionName 2.0.0, minSdk 26, targetSdk/compileSdk 36,
  `ndkVersion = "30.0.16248370"` (distinct from the recipe's NDK pin),
  env-first `ONTRACK_*` signing config.
- `crates/ontrack-mobile/android/app/src/main/AndroidManifest.xml` —
  declared permissions: INTERNET, ACCESS_NETWORK_STATE,
  ACCESS_COARSE/FINE_LOCATION, RECORD_AUDIO, READ_EXTERNAL_STORAGE.
- `playstore/google-play.json` — listing copy and
  `privacy.dataSafety` (dataCollected / permissions). Its permissions
  array omits ACCESS_NETWORK_STATE, which the manifest declares —
  reconcile before submission.
- `scripts/keystore.sh`, `scripts/build-android.sh`, `scripts/sign.sh`,
  `scripts/test.sh` — user keystore creation; AAB/APK build; signature
  verification; test loop.
- `fastlane/metadata/android/en-US/images/phoneScreenshots/1.png` and
  `2.png` — the two captured phone screenshots.

## Companion skills

- `light-show-publish` — the offline sibling app; its Data Safety
  answers must never be copied to ONTrack.
- `fdroid-publish` — generic F-Droid mechanics (Gate 4 validation flow).
