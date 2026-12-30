# Touch map — media-voice-add-features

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
  - tts
paths_read:
  - /opt/hatch/bin/tts (machine: primo)
paths_written:
  - $HOME/grok-inbox.md (machine: per-machine binding)
  - $HOME/grok-reports/ (machine: per-machine binding)
  - $HOME/grok-status.md (machine: per-machine binding)
processes_services:
  - none named in the bundle text
sibling_skills:
  - game-nsfw-grammar-author-voiced-long-form-scenes (SK-0312)
  - game-nsfw-voice-build-voice-pipeline (SK-0326)
  - game-nsfw-voice-stage-nsfw-vocalization (SK-0327)
  - media-transcription-transcribe (SK-0491)
  - media-voice-debug (SK-0495)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md
  date: 2026-12-20
  verification: pending batch spot-verification

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: pass
      provisioned_by: flake
      flake_attrs: pass
    - binary: tts
      provisioned_by: host
      note: project TTS CLI of record
