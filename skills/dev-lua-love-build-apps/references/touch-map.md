# Touch map — dev-lua-love-build-apps

What this skill touches across the project, in the exemplar's shape.
Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - love
  - lua
  - luarocks
  - busted
  - zip
  - java (JDK 17)
  - gradle (via love-android gradlew)
  - apksigner
  - cmake
paths_read:
  - $PWD/main.lua, conf.lua (the app under construction)
  - love-android checkout: app/src/embed/assets, app/build.gradle
paths_written:
  - the app project, the .love file, fused Windows bundle, love-android embed assets and signed APK/AAB outputs
processes_services:
  - the LÖVE app during dev and gate runs; the Gradle build during Android packaging
sibling_skills:
  - dev-lua-fullstack-build-apps (general Lua shape)
  - dev-lua-love2d-build-games (game-specific LÖVE work, composed not rprojectd)
  - dev-lua-tiger-style-apply-tiger-style (the code standard)
  - dev-lua-testing-write-tests (test idiom)
  - dev-nix-cross-packaging (packaging layer where Nix pins the toolchain)
external_services:
  - none required; LÖVE and love-android are fetched from their official free sources only

dynamic_loading:
  default: shell, editor, love, busted
  on_condition: Gradle, Android SDK/NDK and apksigner load only for the Android packaging step; Windows fusion tools load only for the Windows bundle

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/framework-docs.md
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme
