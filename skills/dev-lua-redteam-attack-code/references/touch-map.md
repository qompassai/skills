# Touch map — dev-lua-redteam-attack-code

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists and are machine-named (hatch / primo) where a
concrete path remains.

mcp_servers:
  - the project Cheat Engine MCP bridge (memory-analysis class only, designated target process)
mcp_tools:
  - none named in the bundle text
binaries:
  - lua5.1
  - lua (target's declared interpreter)
  - busted (regression specs, via dev-lua-testing-write-tests)
paths_read:
  - the target's tree: environment/sandbox construction, load surfaces, rockspec
paths_written:
  - engagement record and probe scripts in the engagement's own workspace
  - regression specs in the target's spec/ tree (via the fix, not the probe)
processes_services:
  - designated target processes only (test host, isolated seat, copied plugin tree); never a live editor session or production store
sibling_skills:
  - dev-lua-pentest-script-engagements
  - dev-lua-ai-agent-assess-threats
  - dev-lua-interpreter-defend-against-abuse
  - dev-lua-memory-analysis-defend
  - dev-lua-ai-agent-defend-against-malware
  - dev-lua-autonomous-agent-defend
  - dev-lua-artex-operate
  - ai-mcp-mcp-skill-over-mcp-async-drive-cheatengine (memory-analysis bridge)
  - dev-lua-testing-write-tests (regression specs)
  - dev-lua-tiger-style-apply-tiger-style (fixes)
  - security-engagement-govern-run
  - security-redteam-hackerone-run
  - security-wstg-run-checklist
external_services:
  - none named in the bundle text

dynamic_loading:
  default: target interpreter, probe scripts, engagement record
  on_condition:
    - memory-analysis bridge — memory class only, designated target process
    - FFI probes — only where the threat model calls for interpreter-abuse reach
    - network tooling — only inside the engagement's stated scope

provenance:
  generated_from: bundle text (hand-authored with the skill)
  sources: SKILL.md, skill.yaml, references/threat-model.md
  date: 2026-12-29
  verification: self-reported (language-skills-programme-20261229)
