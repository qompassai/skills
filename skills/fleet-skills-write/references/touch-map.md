# Touch map — fleet-skills-write

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - skill_creator
binaries:
  - none named in the bundle text
paths_read:
  - $HOME/workspace/custom-skills/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/custom-skills/local-<name>/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/skill-library-audit-20261201/SUPERPOWERS.md (machine: hatch or primo (mirror trees exist on both))
  - /tmp/payment-system (machine: unspecified in bundle text)
paths_written:
  - $HOME/workspace/bin/skill-trust.py (machine: hatch or primo (mirror trees exist on both))
processes_services:
  - none named in the bundle text
sibling_skills:
  - fleet-skill-trust-record (SK-0272)
external_services:
  - github.com

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/testing-skills-with-subagents.md
  date: 2026-12-20
  verification: pending batch spot-verification
