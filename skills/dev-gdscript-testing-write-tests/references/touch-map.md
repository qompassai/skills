# Touch map — dev-gdscript-testing-write-tests

What this skill touches across the project. Paths use $-variable
form where one exists and are machine-named (hatch / primo) where a
concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - godot (Godot 4, headless; runs the GUT command-line runner)
  - timeout (coreutils; bounds every test run)
paths_read:
  - <project>/project.godot
  - <project>/test/ (the suite under review or extension)
  - the spec or brief naming the behaviours under test
paths_written:
  - <project>/test/**/*.gd (GutTest unit and scene test scripts)
  - throwaway user:// fixtures (temp save/config files written by tests)
processes_services:
  - godot --headless -s addons/gut/gut_cmdln.gd (GUT runner; -gdir / -gtest, -gexit)
sibling_skills:
  - dev-tdd-run (the project 50/50 validation/adversarial split, parent method)
  - dev-gdscript-tiger-style-apply-tiger-style (code standard for test code)
  - dev-gdscript-godot-apply-tiger-style (headless run discipline)
  - dev-gdscript-tdd-drive-development (tests written test-first)
  - dev-gdscript-fullstack-build-apps (the projects whose suites this writes)
external_services:
  - none

dynamic_loading:
  default: this skill plus dev-gdscript-tiger-style-apply-tiger-style
  on_condition:
    - tests are being driven test-first -> dev-gdscript-tdd-drive-development
    - headless run behaviour in question -> dev-gdscript-godot-apply-tiger-style

provenance:
  generated_from: bundle text (authored with the skill)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported, language-skills-programme-20261229
