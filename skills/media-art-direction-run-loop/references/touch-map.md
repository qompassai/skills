# Touch map — media-art-direction-run-loop

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - pass
paths_read:
  - named work closure/census record and its extracted or banked art tree, incl. packed atlases and tree SHA256SUMS (machine: per-work binding; hatch or primo, named in the record)
  - $HOME/memory/2026-11-01.md (machine: per-machine binding)
  - $HOME/workspace/<topic>/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/doujin-style-consumer-20261129/REPORT.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/hypnosis-doujin-corpus-20261027/corpus/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/primo-local-edit-route-20261127/ (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/style-consistency-review-20261207/ADAPTATION-REGISTER.md (machine: hatch or primo (mirror trees exist on both))
  - $XDG_DATA_HOME/primo-local-edit-route/edit-local.py (machine: per-machine binding)
paths_written:
  - $HOME/workspace/<topic>/ (machine: hatch; artwork, keeper-chain notes and rejected versions — never a repo)
processes_services:
  - none named in the bundle text
sibling_skills:
  - game-character-produce-character-art (SK-0353)
  - media-img2video-produce (SK-0474)
  - media-manga-produce-pages (SK-0475)
external_services:
  - media.generate_image hosted edit route (fallback or comparison only, reason recorded; never the default)

provenance:
  generated_from: bundle text (text-extracted), corrected against SKILL.md on review
  sources: SKILL.md, references/local-route-rubric.md, skill.yaml, evals/evals.json
  date: 2026-12-23
  verification: reviewed 2026-12-23 against the bundle text; paths_written and external_services corrected from false "none" entries

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: pass
      provisioned_by: flake
      flake_attrs: pass
