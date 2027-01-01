---
name: tao-virtualenv-run-job
description: Run a Python job locally in a plain virtualenv — no Docker — with durable on-disk job state and a cancellation that is guaranteed to kill the right process. Use for project Python jobs (training scripts, batch transforms, eval runs) that need supervision, status, and a safe stop.
compatibility: Requires a POSIX host with python3 and a plain virtualenv for the job, pidfd support for the cancellation discipline where available, and — for primo GPU jobs — the primo broker's resource-claim and headroom rules satisfied before launch; no container runtime is required or used.
metadata:
  domain: infrastructure
  language: python
  content_label: privileged-ops
---

<!-- Provenance: adapted from NVIDIA skill `tao-run-on-virtualenv` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. Method re-authored; the pattern fits the workstation, where the project runs jobs directly rather than in containers. -->

# Local venv job runner

Docker is not a prerequisite for a supervised job. The runner contract:

## State on disk

Each job gets a directory: spec (command, env, working dir), `pid` file, log, status file, exit record. Status is read from the files, never from a supervisor's memory — any tool can answer "what is job X doing" by reading the directory, including after the supervisor dies.

## Launch

Start the job in its own process group from the venv's interpreter, with the environment written into the spec first (device pins, scrubbed CUDA flag vars for build steps, `CUDA_DEVICE_ORDER` where assumed). Record the PID and the process-group id. Verify within seconds that the PID is alive and is the intended interpreter running the intended script — a PID that recycled or a wrapper that exec'd elsewhere is caught here, not at cancel time.

## Cancel — pidfd discipline

Cancel signals the recorded process (via pidfd where available, so a recycled PID can never receive a signal meant for the job) and then its process group for children. Pattern-based kills (`pkill -f …`) are forbidden: they match the cancelling command's own text and other tenants' jobs. After signalling, verify death and write the exit record (`cancelled`, signal, timestamp). A job whose children survive it is reported as such — orphaned GPU processes are a the workstation incident class, not a footnote.

## The workstation notes

Long jobs launch detached so session death doesn't take them; GPU jobs state their card and memory claim in the spec (broker headroom rule applies before launch, not after OOM).

## Guardrails

- Preconditions: the job's spec (command, env, working dir) is written into its job directory before launch, and the launched PID is verified within seconds to be the intended interpreter running the intended script.
- Forbidden: pattern kills (pkill -f and any match-by-command-text route) — cancellation signals the recorded process via pidfd where available, then its process group; reading job status from a supervisor's memory instead of the on-disk state files; launching a GPU job without its card and memory claim stated in the spec.
- Stop conditions: the recorded PID cannot be verified as the job's own process, or children survive a cancellation — the job is reported as such, never as cleanly stopped.
- user-escalation: a job whose orphaned processes hold a GPU is a primo incident, reported to the user with the surviving PIDs, not quietly retried.

## Outputs

- Artefacts: the job directory per job — spec (command, env, working dir), pid file, log, status file, and exit record — written by the runner, not reconstructed afterwards.
- Homes: each job's directory lives at the home the launch named; status is answered by any tool reading that directory, including after the supervisor dies.
- Formats: the on-disk state files are the contract — status, liveness, and outcome are read from them mechanically, never from a supervisor's memory.
- Verification: the PID is verified within seconds of launch as the intended interpreter running the intended script, and after a cancellation death is verified and the exit record written (cancelled, signal, timestamp).
- Failure output: the exit record with its classification — including a job whose children survived it, reported as such with the survivors named.
