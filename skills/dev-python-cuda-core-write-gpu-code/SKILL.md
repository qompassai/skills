---
name: dev-python-cuda-core-write-gpu-code
description: Write Python GPU code the cuda.core way (Program, launch, Device, Stream) with cuda-pathfinder for headers/libraries — for estate Python-side CUDA work around PyTorch inference, whisper, and Clef. Use instead of PyCUDA idioms or hard-coded CUDA paths.
compatibility: >
  Requires Python with cuda-core, cuda-bindings and cuda-pathfinder on the CUDA 13 line (primo toolkit; CUDARC_CUDA_VERSION=13040), a CUDA-capable GPU, and PyTorch or CuPy only where interop is used. Package installs go through the estate package-intake gate, never from inside a debugging session.
metadata:
  domain: software-development
  language: python
---

<!-- Provenance: adapted from NVIDIA skill `cuda-python` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43), licence Apache-2.0. Re-authored in estate form: the source skill's bare pip/conda install lines are replaced by the estate package-intake gate, and its clone-the-repo suggestion is dropped. -->

# CUDA Python, estate form

## Rules

- Prefer `cuda.core` (Program / launch / Device / Stream) over raw `cuda.bindings` calls; drop to bindings only for a named gap.
- Never hard-code `/usr/local/cuda` or a toolkit path. Locate headers and libraries through cuda-pathfinder; on primo the toolkit is CUDA 13 (CUDARC_CUDA_VERSION=13040) — code that assumes 12.x paths is wrong here.
- Check every bindings return: the bindings layer returns (err, result) tuples, and an unchecked err is a silent failure that surfaces three calls later as garbage.
- Interop: share memory with PyTorch/CuPy through the documented interop surface (DLPack / `__cuda_array_interface__`), never by copying pointers out of reprs or private attributes.

## Package intake (estate gate, replaces any install line)

Installing `cuda-core` / `cuda-bindings` / `cuda-pathfinder` is a package act: it goes through the estate's normal package authorisation for the target environment, pinned to the CUDA 13 line (`cuda-core[cu13]` class), and is recorded in the lane record. Never install from inside a debugging session to "just try it".

## Primo facts

- torch enumerates the A6000 as cuda:0 under default order (opposite nvidia-smi). Python code that selects devices by nvidia-smi index is wrong; select by name/UUID or set `CUDA_DEVICE_ORDER=PCI_BUS_ID` before interpreter start when the code assumes PCI order.
- The 4070 Laptop has 8 GB — any test that must fit the small card says so and bounds its allocations.

## Procedure

1. State the interop partners (torch? CuPy? none) and the device-selection rule before writing code.
2. Write the cuda.core path; keep bindings use behind one wrapper with error checks.
3. Verify: run on both cards where the code is device-sensitive; assert the device name at start-up in the test, not in production prints.

## Outputs

- Artefacts: the cuda.core GPU code (Program / launch / Device / Stream), its interop surface where used, and the run record
- Homes: the project tree under work; package changes stay in the environment's intake record
- Formats: Python in cuda.core idiom — bindings only for a named gap, every (err, result) tuple checked, headers and libraries located through cuda-pathfinder, never a hard-coded toolkit path
- Verification: the kernel runs on the named GPU (selected by name or UUID) and its outputs check against the CPU or PyTorch reference the brief names
- Failure output: the unchecked or failed bindings call named with its error — a silent failure surfaced three calls later is reported as this skill's defect class
