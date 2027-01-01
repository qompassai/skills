---
name: tao-artifacts-keep
description: Keep a job's spec and its run record as typed artifacts with fixed schemas — a spec bundle that fully describes the intended work, and a job record with a closed status vocabulary — so any later reader (human or agent) can reconstruct what was asked, what ran, and how it ended without reading chat. Use for training, batch, benchmark, and pass jobs.
metadata:
  domain: infrastructure
---

<!-- Provenance: adapted from NVIDIA skill `tao-artifacts` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. Schema discipline re-authored to project record conventions. -->

# Typed job artifacts

Two artifacts per job, both files, both schema-shaped:

## Spec bundle (before the run)

A nested document (never flat dotted keys — nesting is the structure) carrying: the job kind; full inputs with paths and hashes; the complete configuration as data, not prose; resource claim; success and failure conditions; the record location this spec will produce. If it isn't in the bundle, it wasn't specified — later claims about intent are checked against the bundle, not against memory.

## Job record (during and after)

One record per run, updated in place, with a **closed status vocabulary**: `queued`, `running`, `succeeded`, `failed-infra`, `failed-program`, `cancelled`, `blocked`. No synonyms, no free-text statuses — a status outside the vocabulary is a schema violation, because downstream tooling (trackers, sweeps, rollups) reads these mechanically. The record carries: spec reference, start/end times, the exact command as run, log paths, outputs with hashes, and the failure classification where applicable.

## Rules

- Artifacts are append-respecting: corrections are dated amendments, never silent rewrites (project rule 13 applies to verdicts recorded here).
- A job with no spec bundle is a chat act, not a job — fine for small work, and labelled as such.
- Schemas change by versioning the artifact type, not by quietly adding fields; readers must be able to reject an unknown version loudly.

## Guardrails

- Preconditions: the spec bundle exists before the run it describes — a job with no spec bundle is a chat act and is labelled as such, never retro-fitted with a bundle.
- Forbidden: a status outside the closed vocabulary; silent rewrites of either artifact (corrections are dated amendments); adding schema fields quietly instead of versioning the artifact type.
- Stop conditions: a reader meets an unknown artifact version — it rejects loudly and the job's record is not consumed until the version is resolved.
- user-escalation: changing a schema version, or retiring an artifact type other records depend on, is named to the user before it lands.

## Outputs

- Artefacts: two files per job — the spec bundle (nested, never flat dotted keys: job kind, inputs with paths and hashes, full configuration as data, resource claim, success and failure conditions, the record location it will produce) and the job record (spec reference, times, exact command, log paths, outputs with hashes, failure classification where applicable).
- Homes: the record location is declared inside the spec bundle before the run; both artifacts live where the bundle says, not in chat.
- Formats: the fixed schemas and the closed status vocabulary (queued, running, succeeded, failed-infra, failed-program, cancelled, blocked) are the machine contract — downstream tooling reads these mechanically.
- Verification: a later reader can reconstruct what was asked, what ran, and how it ended from the two artifacts alone; a status outside the vocabulary is a schema violation on sight.
- Failure output: the job record itself, closed with its failed-infra or failed-program status and classification — never a job that ends without its record updated.
