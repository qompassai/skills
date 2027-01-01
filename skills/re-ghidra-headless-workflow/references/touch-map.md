# Touch map — re-ghidra-headless-workflow

What this skill touches across the estate. Paths are machine-named
(hatch / primo) where concrete. Verified against live primo artefacts
2027-01-01.

mcp_servers:
  - none (standalone Ghidra CLI, not the fathom MCP surface)
binaries:
  - primo /usr/bin/ghidra-analyzeHeadless (ghidra 12.2-1)
  - primo /opt/ghidra (estate Ghidra tree)
  - primo /usr/bin/pyghidra (PyGhidra, paired with Ghidra 12.2)
paths_read:
  - the seat copy of the subject binary; the lane's own postScripts
paths_written:
  - the Ghidra project (plain home-level project root); exported artefacts in the seat workdir
processes_services:
  - none (batch CLI work in a seat only)
sibling_skills:
  - re-triage-native-binary (upstream triage route)
  - ai-mcp-mcp-skill-over-mcp-async-operate-fathom-ghidra-projects (the fathom-MCP surface — different route, not this skill)
external_services:
  - none

provenance:
  generated_from: SKILL.md text + primo tooling census (CLUSTER-RE.md tooling table, re-verified 2027-01-01)
  date: 2027-01-01
  verification: tool versions re-checked live on primo 2027-01-01
