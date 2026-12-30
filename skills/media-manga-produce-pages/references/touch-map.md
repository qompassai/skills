# Touch map — media-manga-produce-pages

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - python3
paths_read:
  - $HOME/workspace/dialogue-consumer-20261129/REPORT.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/doujin-style-consumer-20261129/REPORT.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/hypnosis-doujin-corpus-20261027/corpus/<slug>/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/hypnosis-doujin-corpus-20261027/corpus/<slug>/DIALOGUE.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/hypnosis-video-corpus-20261128/corpus/<slug>/DIALOGUE.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/manga-pilot-20261123/ (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - $HOME/workspace/manga-lettering-v2-20261128/BUILD-RECORD.md (machine: hatch or primo (mirror trees exist on both))
processes_services:
  - none named in the bundle text
sibling_skills:
  - ai-mcp-mcp-skill-over-mcp-async-enrol-boudoir-templates (SK-0029)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md, references/dialogue-devices.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3
