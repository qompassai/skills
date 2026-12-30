# Touch map — game-design-author-boundary-card

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - card_check
paths_read:
  - $HOME/workspace/bin/card_check (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/vase-test-design-20261212/DESIGN.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/vase-test-design-20261212/card-check/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/vase-test-design-20261212/cards/PATTERN.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/vase-test-design-20261212/cards/TEMPLATE.md (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - $HOME/workspace/vase-test-design-20261212/cards/kaisa.md (machine: hatch or primo (mirror trees exist on both))
processes_services:
  - none named in the bundle text
sibling_skills:
  - game-authoring-animate-a-character (SK-0341)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/CARD-TEMPLATE.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: card_check
      provisioned_by: host
      note: project script
