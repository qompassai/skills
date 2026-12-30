# Touch map — game-authoring-video-reference-performance-transfer

Performance transfer pipeline: extract a performance from reference video (BlazePose, RTMW/DWPose donor ONNX), extend/clean/retarget an project rig, bake springs and face binding, and freeze a torogao-motion-clip/2 — driven by the bundled Python scripts.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - python3 — runs scripts/extract_v2.py, scripts/donor_rtmw.py, scripts/build_extended_rig.py, scripts/assemble_v2.py, scripts/secondary.py, scripts/facebind.py, scripts/bake_compute3.py, scripts/bake_render2.py, scripts/finish_v3.py in this bundle
  - blender — bake stage: clip to Blender keys (bake_compute3.py / bake_render2.py); no path named in the bundle
paths_read:
  - the reference performance video (path per task)
  - examples/char_wrenna.json in this bundle (machine: hatch) — worked-example character config
  - the target character rig (path per project)
paths_written:
  - the frozen torogao-motion-clip/2 clip and baked artefacts, in the project/lane workdir (path per task)
processes_services:
  - none named — no unit, process or port in the bundle
sibling_skills:
  - game-authoring-turn-video-to-rig-animation (SK-0350)
  - game-authoring-author-springs (SK-0344)
external_services:
  - huggingface.co — RTMW/DWPose ONNX models from HF repo yzd-v/DWPose (MMPose, Apache-2.0); public model download, no credential named

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, scripts/*.py, examples/char_wrenna.json
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-05)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3
    - binary: blender
      provisioned_by: host
      note: project pins the official Blender build on primo (/opt/Blender); nixpkgs blender is not the build of record
