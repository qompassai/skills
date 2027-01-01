# Touch map — re-identify-and-unpack-packers

What this skill touches across the estate. Paths are machine-named
(hatch / primo) where concrete. Verified against live primo artefacts
2027-01-01.

mcp_servers:
  - none (standalone CLI tools)
binaries:
  - primo /usr/bin/retdec-unpacker (retdec-git v5.0.r81.g94505857-2)
  - stock UPX control binary, in-seat only (primo has no upx package; D5-proven route)
paths_read:
  - the seat copy of the subject binary
paths_written:
  - the seat workdir: identification record; the verified unpacked copy
processes_services:
  - none (batch CLI work in a seat only)
sibling_skills:
  - re-triage-native-binary (upstream)
  - re-analyze-obfuscation / re-handle-anti-analysis (custom-runtime exits)
external_services:
  - none

provenance:
  generated_from: SKILL.md text + primo tooling census (CLUSTER-RE.md tooling table, re-verified 2027-01-01)
  date: 2027-01-01
  verification: tool versions re-checked live on primo 2027-01-01
