# Touch map — dev-gdscript-fullstack-build-apps

What this skill touches across the project. Paths use $-variable
form where one exists and are machine-named (hatch / primo) where a
concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - godot (Godot 4, headless; reference build 4.7.2 per the Tiger Style pair)
  - gdformat, gdlint (godot-gdscript-toolkit; run where installed, absence reported)
  - timeout (coreutils; bounds every headless run)
paths_read:
  - <project>/project.godot, export_presets.cfg
  - the build spec (scene trees, data fields, save format) named by the brief
paths_written:
  - <project>/ scenes (.tscn), scripts (.gd), resources (.tres), test/ (GUT tests)
  - scratch copies of the project for gate runs (Godot passes write .godot/ and .gd.uid sidecars)
processes_services:
  - godot --headless (import, run, export, GUT command-line runner)
sibling_skills:
  - dev-gdscript-godot-apply-tiger-style (engine/CLI standard, composed)
  - dev-gdscript-tiger-style-apply-tiger-style (language standard, composed)
  - ai-mcp-mcp-skill-over-mcp-async-build-godot-scenes (scene construction from spec, composed)
  - dev-gdscript-testing-write-tests (test layer depth)
  - dev-gdscript-tdd-drive-development (test-first features)
external_services:
  - none

dynamic_loading:
  default: this skill plus the two Tiger Style skills
  on_condition:
    - building or reviewing a scene -> ai-mcp-mcp-skill-over-mcp-async-build-godot-scenes
    - writing the test layer -> dev-gdscript-testing-write-tests
    - feature driven test-first -> dev-gdscript-tdd-drive-development

provenance:
  generated_from: bundle text (authored with the skill)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported, language-skills-programme-20261229
