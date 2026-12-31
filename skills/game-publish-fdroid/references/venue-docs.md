# References — F-Droid venue documentation

All fetched from F-Droid's own documentation at authoring (2026-12-31);
re-fetch at each release.

- Inclusion policy (FLOSS, forbidden SDKs, FLOSS toolchain, binary
  dependencies): https://f-droid.org/docs/Inclusion_Policy/
- Quick start (fdroiddata merge request, `metadata/<id>.yml`, fastlane
  layout, signing routes):
  https://f-droid.org/docs/Submitting_to_F-Droid_Quick_Start_Guide/
- Developer FAQ (signing by F-Droid key by default, reproducible-build
  alternative, metadata sources):
  https://f-droid.org/docs/FAQ_-_App_Developers/

## Project paths and companions

- Companion skills: `release-fdroid-publish` (generic mechanics — this
  skill builds on it), `game-publish-core` (field sheet, split, record
  shape), `game-publish-google-play`, `game-publish-website`.
- fdroiddata checkout and the `fdroid` tooling run on primo via hatch
  `~/workspace/bin/primo-ssh`; game mirrors at primo `~/.GH/Qompass/<repo>`.
