---
name: tao-launch-run-workflow
description: Launch a long-running job (training, batch processing, benchmark campaign) only after a written pre-launch gate passes and the launch record exists — record first, launch second, and classify every failure as infrastructure or program before any retry. Use for any project job expected to run longer than a few minutes or consume scarce GPU.
compatibility: Requires the target host's job record home and, for primo heavy compute, the primo broker with its resource-claim and headroom rules satisfied before launch; a job expected to consume scarce GPU is launched only through that broker route, never as a session child.
metadata:
  domain: infrastructure
  content_label: privileged-ops
---

<!-- Provenance: adapted from NVIDIA skill `tao-launch-workflow` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. Method re-authored for project tasks and the the workstation broker. -->

# Launch gate: record, then launch

## Pre-launch gate (all nine, in writing)

1. Command line / config frozen and hashed or copied into the record.
2. Inputs exist, at the recorded paths, with sizes/hashes where they matter.
3. Output location exists, is writable, and has room (check free space on the target filesystem — on the workstation, root and bulk2 are different answers).
4. Resource claim stated: GPU(s) by name, expected memory, expected duration; broker/headroom rule satisfied for heavy compute.
5. Environment traps checked: device-order rule, env vars scrubbed for detached builds (`NVCC_PREPEND_FLAGS`/`CUDAFLAGS`), working directory explicit.
6. Kill/cancel method known before launch (exact PID or job handle — never a pattern kill).
7. Log location and the first checkpoint/heartbeat to expect, with a deadline for it.
8. Success condition and failure condition, both observable.
9. The record file exists with items 1–8 filled. **The record precedes the launch, always** — a job whose record is written afterwards is an unrecorded job.

## Failure classification before retry

Every failed job is classified before anything re-runs:

- **Infrastructure**: resource contention, filesystem, network, environment trap, co-tenant. Cure the cause; the program is presumed innocent.
- **Program**: the job's own code/config/data. Fix forward in the open; infrastructure is presumed innocent.

Misclassification is how tasks burn hours re-running broken code on a healthy box, or debugging a healthy program on a wedged one. The classification and its evidence go in the record.

## Detached-launch rule (the workstation)

Jobs that must survive their launching session are launched detached; a broker job spawned as a session child dies with the session. State the launch shape in the record.

## Guardrails

- Preconditions: all nine pre-launch gate items are filled in the record in writing — the record precedes the launch, always; a job whose record is written afterwards is an unrecorded job.
- Forbidden: launching before the gate passes; retrying any failure before it is classified infrastructure or program, with the evidence in the record; pattern kills (the kill method is the exact PID or job handle recorded at launch); launching a session-surviving job as a session child on primo.
- Stop conditions: any gate item cannot be filled truthfully — output room, resource claim, kill method, first-heartbeat deadline — the launch does not happen and the unfilled item is the report.
- user-escalation: a resource claim beyond the broker's standing headroom, or a launch expected to run past the window the user approved, is the user's ruling before launch.

## Outputs

- Artefacts: the launch record — the nine gate items in writing, the frozen command/config, resource claim, kill method, log location, and first-heartbeat deadline — and the job's outcome with every failure classified infrastructure or program with its evidence.
- Homes: the record file exists at its named home before launch; logs land at the location the record names.
- Formats: the record is the contract — a later reader (tracker, sweep, rollup) reads the job's state from it mechanically, not from chat.
- Verification: the first checkpoint or heartbeat arrives by its recorded deadline, or the miss is itself recorded and classified before any retry.
- Failure output: the classification and its evidence in the record — never an unclassified retry, and never a job reported launched whose record was written afterwards.
