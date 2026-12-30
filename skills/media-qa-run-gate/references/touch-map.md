# Touch map — media-qa-run-gate

Deterministic, fully local media-QA gate over finished audio/video/still files before delivery: loudness/true-peak/LRA presets, dead air, clipping, black/frozen frames, stream alignment, caption offset, narration pace, presenter-name and format checks, reported per-check PASS/FAIL/SKIP with measured values, fail-closed.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - ffmpeg / ffprobe — system binaries on PATH, used by the gate's scripts for all probing and filter statistics (machine: primo for project media, of record; the gate runs wherever ffmpeg and the media are)
  - python3 — $HOME/workspace/custom-skills/media-qa-run-gate/scripts/media_qa.py (machine: hatch) — `media_qa.py check FILE_OR_DIR --preset <podcast|youtube|ebu|web|sfx> [--script captions.vtt] [--only/--skip …] --json`
  - python3 — $HOME/workspace/custom-skills/media-qa-run-gate/scripts/make_controls.py (machine: hatch) — synthesises the positive-control set
paths_read:
  - the media file or directory under check, plus its optional caption/script file (.vtt/.srt/.txt) (machine: undetermined — caller-supplied; project media of record is on primo)
  - $HOME/workspace/custom-skills/media-qa-run-gate/references/CHECKS.md (machine: hatch)
paths_written:
  - the gate's JSON report, filed with the deliverable (verdict pack, episode folder or festival submission dir; exact path per deliverable)
  - /tmp/media-qa-controls — the positive-control set in the bundle's re-validation run (machine: hatch)
processes_services:
  - none (file-based analysis only; nothing is played aloud and no server is started)
sibling_skills:
  - media-video-census (SK-0493) — the aligned census instrument: same ebur128 / silencedetect / blackdetect settings, census measures and this gate judges
external_services:
  - none (fully local: ffmpeg/ffprobe + stdlib Python, no network, no API keys; the upstream hosted vision check `looks_ok` is refused by name and not implemented)

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, references/CHECKS.md, scripts/media_qa.py, scripts/make_controls.py
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-09)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: ffmpeg
      provisioned_by: flake
      flake_attrs: ffmpeg
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3
    - binary: ffprobe
      provisioned_by: flake
      flake_attrs: ffmpeg
