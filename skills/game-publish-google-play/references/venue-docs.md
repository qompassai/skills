# References — Google Play venue documentation

All fetched from Google's own documentation at authoring (2026-12-31);
re-fetch at each release — policy moves.

- Registration fee (US$25 one-time) and account setup:
  https://support.google.com/googleplay/android-developer/answer/6112435
- Developer verification (identity document; Android-device verification
  for new personal accounts):
  https://support.google.com/googleplay/android-developer/answer/10841920
- Closed test for personal accounts created after 2023-11-13 (12 testers,
  14 days, production application):
  https://support.google.com/googleplay/android-developer/answer/14151465
- Target API requirements (API 36 floor from 2026-08-31):
  https://support.google.com/googleplay/android-developer/answer/11926878
- Content ratings (IARC) and target audience:
  https://support.google.com/googleplay/android-developer/answer/9859655
- Data safety form (required even with no data collection):
  https://support.google.com/googleplay/android-developer/answer/10787469
- Play App Signing (mandatory enrollment for new apps):
  https://developer.android.com/studio/publish/upload-bundle

## Project paths

- Primo via hatch `~/workspace/bin/primo-ssh`; game mirrors at primo
  `~/.GH/Qompass/<repo>`.
- bundletool / aapt2 / readelf run on primo against the built artefact.
- Companion skills: `game-publish-core` (field sheet, split, record
  shape); `game-publish-fdroid`, `game-publish-website` (sibling
  channels).
