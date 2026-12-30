# Touch map — dev-gdscript-godot-build-apps

What this skill touches across the project, in the exemplar's shape.
Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - godot
  - keytool
  - java (OpenJDK 17)
  - adb (Android platform-tools)
paths_read:
  - $PWD/project.godot, export_presets.cfg (the project under construction)
  - Android SDK installation (paths set in Editor Settings)
paths_written:
  - the project tree, export_presets.cfg, build/ exports per platform (exe, linux binaries, APK, AAB)
processes_services:
  - the Godot editor and headless export processes during dev and gate runs
sibling_skills:
  - ai-mcp-mcp-skill-over-mcp-async-build-godot-scenes (scene construction — composed, not rprojectd)
  - dev-gdscript-fullstack-build-apps (general GDScript shape)
  - dev-gdscript-tiger-style-apply-tiger-style (the code standard)
  - dev-gdscript-testing-write-tests (test idiom)
  - dev-nix-cross-packaging (packaging layer where Nix pins the engine)
external_services:
  - none required; Godot and templates come from the official free sources only

dynamic_loading:
  default: shell, editor, godot headless
  on_condition: Android SDK, keytool and adb load only for the Android export and signing steps

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/framework-docs.md
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme
