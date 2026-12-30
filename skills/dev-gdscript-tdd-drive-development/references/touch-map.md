# Touch map — dev-gdscript-tdd-drive-development

What this skill touches across the project. Paths use $-variable
form where one exists and are machine-named (hatch / primo) where a
concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - godot (Godot 4, headless; runs the GUT command-line runner)
  - timeout (coreutils; bounds every cycle's test run)
paths_read:
  - the brief or design record naming the agreed seams
  - <project>/project.godot, <project>/test/
paths_written:
  - <project>/test/**/*.gd (the failing test or test scene, written first)
  - <project>/ scripts (.gd) and scenes (.tscn) changed in the GREEN step
processes_services:
  - godot --headless -s addons/gut/gut_cmdln.gd (per-cycle -gtest runs; full-suite -gdir runs)
sibling_skills:
  - dev-tdd-run (parent method; governs where this skill is silent)
  - dev-gdscript-testing-write-tests (GUT idiom in depth)
  - dev-gdscript-tiger-style-apply-tiger-style (language standard)
  - dev-gdscript-godot-apply-tiger-style (engine/headless discipline)
  - dev-gdscript-fullstack-build-apps (features built inside whole projects)
external_services:
  - none

dynamic_loading:
  default: this skill plus dev-tdd-run
  on_condition:
    - test idiom question (doubles, scene tests, parameterization) -> dev-gdscript-testing-write-tests
    - style question on code under change -> dev-gdscript-tiger-style-apply-tiger-style

provenance:
  generated_from: bundle text (authored with the skill)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported, language-skills-programme-20261229
