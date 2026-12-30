# Touch map — media-transcription-transcribe

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - ffprobe
  - pass
paths_read:
  - $HOME/.GH/Qompass/OpenChatCut/public/whisper-cli/linux-x64/whisper-cli (machine: hatch or primo (mirror trees exist on both))
  - $HOME/MEMORY.md (machine: per-machine binding)
  - $HOME/TOOLS.md (machine: per-machine binding)
  - $HOME/memory/2026-11-25.md (machine: per-machine binding)
  - $HOME/workspace/bin/primo-ssh (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/headhack-20261102/MANIFEST.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/hypnosis-video-corpus-20261128/AUDIO-STUDY.md (machine: hatch or primo (mirror trees exist on both))
  - $HOME/workspace/video-transcripts-20261102/ (machine: hatch or primo (mirror trees exist on both))
  - $XDG_DATA_HOME/pax/playlist-extraction-20261102/ (machine: per-machine binding)
  - /usr/share/whisper.cpp-model-large-v3-turbo/ggml-large-v3-turbo.bin (machine: unspecified in bundle text)
paths_written:
  - none named in the bundle text
processes_services:
  - none named in the bundle text
sibling_skills:
  - none named in the bundle text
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
    - binary: ffprobe
      provisioned_by: flake
      flake_attrs: ffmpeg
    - binary: pass
      provisioned_by: flake
      flake_attrs: pass
