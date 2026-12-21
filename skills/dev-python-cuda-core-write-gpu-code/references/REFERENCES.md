# Documented basis

Primary sources the procedure in `SKILL.md` rests on, as recorded in
the skill's own text. `SKILL.md` prints no `https://` URL; its source
is recorded in the provenance comment at the top of the file.

## External sources

- **NVIDIA skill `cuda-python`** (github.com/NVIDIA/skills @
  1c25de31e8c7b7beadace9a26f6d733c0cb90b43), licence Apache-2.0 — the
  source skill this one was adapted from, per the provenance comment
  in `SKILL.md`. Re-authored in project form: the source skill's bare
  pip/conda install lines are replaced by the project package-intake
  gate, and its clone-the-repo suggestion is dropped.

## Internal basis (named in `SKILL.md`)

- The documented CUDA Python surface the procedure is written against:
  `cuda.core` (Program / launch / Device / Stream) preferred over raw
  `cuda.bindings`, with `cuda-pathfinder` for header/library
  discovery, and the documented PyTorch/CuPy interop surface (DLPack /
  `__cuda_array_interface__`).
- The project package-intake gate (§ "Package intake (project gate,
  replaces any install line)"): package authorisation for the target
  environment, pinned to the CUDA 13 line (`cuda-core[cu13]` class),
  recorded in the task record.
- The the workstation facts recorded in the skill: CUDA 13 toolkit
  (CUDARC_CUDA_VERSION=13040), torch's default device enumeration
  (A6000 as cuda:0, opposite nvidia-smi), and the 4070 Laptop's 8 GB
  bound.
