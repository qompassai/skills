# Touch map — re-triage-native-binary

What this skill touches across the estate. Paths are machine-named
(hatch / primo) where concrete. Verified against live primo artefacts
2027-01-01.

mcp_servers:
  - none (standalone CLI tools, not an MCP surface)
binaries:
  - primo /usr/bin/retdec-decompiler, retdec-fileinfo (retdec-git v5.0.r81.g94505857-2)
  - primo /usr/bin/r2 (radare2 6.2.2-1)
  - primo /usr/bin/file, readelf, objdump, strings, sha256sum (binutils)
paths_read:
  - the seat copy of the subject binary only
paths_written:
  - the seat workdir: triage record, decompile artefact
processes_services:
  - none (batch CLI work in a seat only)
sibling_skills:
  - re-identify-and-unpack-packers (RE-4 routing target)
  - re-handle-anti-analysis (RE-7 routing target)
  - re-analyze-obfuscation (RE-6 routing target)
  - re-ghidra-headless-workflow (depth route)
external_services:
  - none

provenance:
  generated_from: SKILL.md text + primo tooling census (CLUSTER-RE.md tooling table, re-verified 2027-01-01)
  date: 2027-01-01
  verification: tool versions re-checked live on primo 2027-01-01
