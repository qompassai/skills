# Touch map — learning-codebase-teach

Explanation-only skill: it investigates a codebase, subsystem or change the user names (code, diff and history read directly from that artefact) and answers in chat; it changes nothing.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - none
paths_read:
  - undetermined: the target codebase / change — its path is whatever artefact the user names for the question, on the machine that artefact lives on; the bundle fixes no path
  - $HOME/workspace/custom-skills/learning-codebase-teach/references/investigation.md and references/upstream-provenance.md (machine: hatch)
paths_written:
  - none (the explanation is the chat reply; no files are written)
processes_services:
  - none (no service or process is started; opening a diff/debugger view, when used, is the host session's own tooling, not a service this skill runs)
sibling_skills:
  - learning-course-teach (SK-0629) — the sibling teach skill, for a topic as a course
external_services:
  - none (no external service is contacted; history/design reasons are recovered from the local record)

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill-card.md, references/investigation.md, references/upstream-provenance.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-09)
