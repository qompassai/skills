# Touch map — game-authoring-run-rotoscope-route

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - ffmpeg
  - ffprobe
  - rotoscope-overlay
  - rotoscope-retime
  - torogao-render3d
paths_read:
  - $HOME/workspace/guilty-gear-style-re-20261102/RE.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/research_notes/zzz-pipeline-reference-20261124-2228/report.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/rotoscope-route-20261206/ROUTE.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/rotoscope-route-20261206/proof/PROOF-RUN.md (machine: hatch or primo (mirror trees exist on both))
paths_written:
  - none named in the bundle text
processes_services:
  - none named in the bundle text
sibling_skills:
  - game-nsfw-grammar-author-cinematic-locked-3d (SK-0293)
  - game-nsfw-grammar-author-drawn-pose-cadence (SK-0295)
  - game-nsfw-grammar-author-held-cel-animation (SK-0299)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md
  date: 2026-12-20
  verification: author spot-verified 2026-12-20 (batch mechanical-06 sample)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: ffmpeg
      provisioned_by: flake
      flake_attrs: ffmpeg
    - binary: ffprobe
      provisioned_by: flake
      flake_attrs: ffmpeg
    - binary: rotoscope-overlay
      provisioned_by: host
      note: project tool
    - binary: rotoscope-retime
      provisioned_by: host
      note: project tool
    - binary: torogao-render3d
      provisioned_by: host
      note: project torogao tool
