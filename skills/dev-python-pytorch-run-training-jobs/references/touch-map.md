# Touch map — dev-python-pytorch-run-training-jobs

What this skill touches across the estate. Paths use $-variable form wherever a variable form exists and are machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - uv
  - python3 (torch)
  - nvidia-smi (telemetry only — never device selection)
paths_read:
  - hatch the hatch tools-note file primo torch enumeration trap record (2026-11-28 Whisper OOM)
  - the job tree:  (job config, data provenance record)
  - primo heavy-compute broker state (admission check)
paths_written:
  - the job tree: checkpoints/ (named-cadence checkpoints)
  - the job tree: run-record (qualification, contract, eval result, decision)
processes_services:
  - the training job itself, admitted through the primo heavy-compute broker for heavy runs
sibling_skills:
  - dev-python-pytorch-optimize-moe (contract skeleton composed)
  - dev-python-pytorch-tune-memory (loaded on its condition)
  - dev-python-pytorch-offload-to-cpu (loaded on its condition)
  - dev-python-pytorch-pack-sequences (loaded on its condition)
  - dev-python-pytorch-adopt-cuda-graphs (loaded on its condition)
external_services:
  - none (native uv + torch route only; no hosted training service, no container route)

provenance:
  generated_from: bundle text (author-written at authoring time)
  sources: SKILL.md, skill.yaml
  date: 2026-12-31
  verification: artefacts named in references verified firsthand on primo 2026-12-31 via hatch the hatch primo-ssh wrapper

dynamic_loading:
  default_surface: uv, python3 with torch, broker admission route
  conditional:
    - each PyTorch optimisation skill: loads on its own stated condition, between runs
