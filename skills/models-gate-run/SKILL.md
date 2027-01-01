---
name: models-gate-run
description: >-
  Run the project model gate (model_gate.py) from its /opt install:
  static analysis of non-GGUF model artefacts (safetensors, PyTorch
  pickle/zip checkpoints, raw pickles, TFLite, ONNX, CTranslate2, Parquet —
  single files or shard-set directories) BEFORE first load,
  the PASS/FAIL/SUSPICIOUS verdict law, quarantine by move, and
  the GGUF deferral to gguf-radar. Use when a model artefact
  enters the project, when a gate verdict needs citing, or when
  checking the gate's version and control batteries. Trigger
  keywords: model-gate, model_gate.py, intake gate, SUSPICIOUS,
  quarantine, control battery.
metadata:
  origin_lane: qompassai
  domain: research-and-evaluation
  content_label: privileged-ops
compatibility: Requires the project install of record on primo — python3 with /opt/model-gate/bin/model_gate.py v1.8.1 (stdlib-only) and its specs tree at /opt/model-gate/specs/; GGUF artefacts additionally require gguf-radar, and a host without the /opt install cannot run the gate.
---

# model-gate — model artefact intake gate (install of record)

## Install of record (/opt) — basis corrected 2026-12-22

- Gate: `/opt/model-gate/bin/model_gate.py`, **v1.8.1**
  (sha256 `752472d6…`, adopted 2026-12-28; control
  battery v20 run ALL PASS against the installed file on
  primo the same day), stdlib-only Python; invoke as
  `python3 /opt/model-gate/bin/model_gate.py PATH`.
  *Superseded basis:* ~~v1.8 (sha256 `c2cd4c85…`)~~ —
  superseded 2026-12-28 by the v1.8.1 adoption (the
  bare-EOCD / `is_zipfile` cure; commission record hatch
  `~/workspace/model-gate-tflite-20261228/RECORD.md`).
  *Superseded basis:* ~~v1.7 (sha256 `5cf6759d…`)~~ —
  superseded 2026-12-28 by the v1.8 adoption (the TFLite
  branch; commission record hatch
  `~/workspace/model-gate-tflite-20261228/RECORD.md`).
  *Superseded basis:* ~~v1.4 (sha256 `1d28dae5…`) as the
  install of record~~ — struck 2026-12-22 by user ruling
  (v1.7 is the sole gate of record) after P-Stack batch 53
  (bundle 03-gate-run) probed the live install at v1.7
  against this section's v1.4 text.
  PATH may be a directory: set mode scans every `.parquet`
  in it (recursively) and adds schema-identity and split
  accounting findings. Artefacts are never unpickled or
  loaded by the gate.
- Specs of record: `/opt/model-gate/specs/` carries the
  control batteries (families A + B, the CT2 case, the
  benign/poisoned control trees, the planted Parquet
  controls in `controls-parquet/`, the planted TFLite
  controls in `controls-tflite/` (built by
  `make_controls_tflite.py`); batteries v13–v20 all
  present, `control_battery_v20.py` is the battery of
  record — v13–v19 retained as history, v18 also serving
  as the extra-regression battery) and the GGUF-deferral
  fixtures. Card: `/opt/model-gate/specs/agent-card.json`
  (version 1.8.1). No config artefacts by design; no
  server.json (CLI binding on the card).
- TFLite adjudication (v1.8.1): a `.tflite` flatbuffer is
  parsed structurally (bounded reader; indices
  range-checked; payloads never read) and appended bytes
  are adjudicated member by member. The appended-zip
  route attempts the bounded `ZipFile` open directly
  (v1.8.1 removed the `zipfile.is_zipfile` gate, whose
  CPython 3.14 answer for the converter's bare-EOCD
  placeholder shape made seven real members read
  SUSPICIOUS on primo under v1.8); the planted
  `good-bare-eocd.tflite` control reproduces that shape
  in battery v20 on both interpreter generations, and
  the 15-member proof re-gate on primo reads 14 PASS +
  the `.binarypb` member SUSPICIOUS (format-unrecognised,
  unchanged).
- Parquet adjudication (v1.4-era description, retained as
  the mechanism of record; not re-verified on the v1.7
  basis by this correction): footer-level checks (PAR1
  magics, footer length, exact metadata consumption,
  schema/chunk consistency, row counts, statistics
  sanity; `created_by` + format version in the verdict)
  plus a byte-array payload scan at codec-free positions
  (dictionary pages, UNCOMPRESSED/GZIP data pages of
  required columns) — pickle/Java/executable payloads
  FAIL. ZSTD/SNAPPY/LZ4 chunks and optional/nested-column
  data pages are metadata-adjudicated only, and every
  affected file prints `parquet-payload-scan-limited` —
  the limit is named, never silent. Split row totals are
  measured and printed UNVERIFIED against dataset cards
  (the gate does not parse cards). Live trial of record:
  CAS-600K, 82/82 shards PASS, set PASS
  (`~/workspace/model-gate-parquet-20261208/RECORD.md`).

## Launch-day hands-on evaluation (adopted 2026-12-27)

When a newly released model lands that the project might
serve or gate, run a small hands-on evaluation on its
launch day, beside this gate — the project form of the
AlphaSignal Bench shape (alphasignal census 2026-12-27,
candidate C4; user ruling 2026-12-27 "Adopt all four"):

- **Private tasks**: a small fixed set of project tasks
  held privately; the task set and its checks are not
  published with the model's prompts.
- **Hidden checks**: results are scored by checks the
  run does not show the model — pass/fail per task plus
  attempts-to-pass.
- **Measured, not vibes**: record cost per successful
  result and latency alongside the scores, in the
  model's intake/gate record, next to its gate verdict.
- This habit complements the static gate; it never
  overrides verdict law below. A model that FAILs or
  reads SUSPICIOUS at the gate is not evaluated — it is
  quarantined.

## Bake-off protocol (adopted 2026-12-27)

When two or more candidate models compete for one slot
(one serving role, one pipeline seat), the comparison
runs as a pre-registered bake-off — the project form of
the scenario-model-comparison mechanism (scenario
census 2026-12-27, candidate R2; user ruling
2026-12-27 "Commission all nine"). The gate above
decides whether a candidate may load at all; the
bake-off decides which gated candidate takes the slot.
It follows these rules:

- **One brief, byte-identical**: every candidate runs
  the same brief, unchanged. A brief edited mid-bake-off
  restarts the bake-off.
- **Criteria pre-registered**: the judging criteria —
  pass/fail lines a checker can apply, with weights
  where the slot needs them — are written into the
  bake-off record before the first candidate runs.
  Criteria written after seeing outputs are not
  criteria; they are rationalisation, and the record
  says so if it happens.
- **Normalization**: hold inputs fixed across
  candidates; pin sample counts; disable any
  prompt-rewriting or enhancement flags a candidate
  offers; record delivered dimensions and other
  delivered-shape facts per candidate. Seeds never
  compare across models — a seed is a within-model
  control only.
- **Budget gate**: before each spend, the arithmetic
  must hold — committed spend + the next exact quote +
  verified reservations ≤ the bake-off's cap. Only
  reservations actually confirmed count as verified;
  an assumed reservation is not arithmetic. If the
  arithmetic fails, stop and propose staged spending
  instead of proceeding.
- **Cost and latency from records**: cost comes from
  exact quotes, latency from run timestamps — never
  from catalogue claims or impressions.
- **Judging**: contact sheets first, then full-size.
  Ambiguous evidence is recorded **UNVERIFIED, never
  a pass** — an item the judges cannot settle does
  not count for the candidate, and the bake-off record
  names it as unsettled.
- **The gate still governs**: a candidate that FAILs
  or reads SUSPICIOUS at intake is out of the bake-off
  entirely — not a low score, an exclusion. The
  bake-off winner still loads only under the verdict
  law below.

## Verdict law

Verdicts: **PASS loads; FAIL/SUSPICIOUS blocks loading,
serving, and agent use.** Blocked artefacts are
quarantined by MOVE, never deleted on scan authority
alone; sanitize-then-rescan is the cure path. GGUF
artefacts are deferred to gguf-radar (see
models-gguf-radar-scan); a no-radar environment fails closed.
Gate trial of record (T-GATES, 2026-12-08, from the /opt
install): 35 direct controls, 0 mismatches (families
A + B, GGUF deferral legs, the fail-closed no-radar
leg). Those figures and the CAS-600K trial above are
**v1.4-era evidence** and are not carried across to
v1.7. Battery of record since the 2026-12-22 basis
correction: `control_battery_v17.py`; its own full run
against the installed v1.7 file is owed — until it
lands, v1.7's evidence is the live probes (batch 53's
doctor probe; the FLiTo intake of 2026-12-21, 9/9
checkpoints PASS through this gate) and nothing more is
claimed.
*Discharge (2026-12-22):* the owed run landed and the
note is discharged by succession. The v17 battery ran
against the installed v1.7 file on 2026-12-22 and scored
50 ok / 2 FAIL — both FAILs missing inputs, not gate
behaviour: its part 1 rested on the two real `.strata`
packs of record, removed 2026-12-16 under a sealed
user ruling (record: hatch
`~/workspace/model-gate-v17-battery-20261222/RECORD.md`).
By user commission the same day, the battery of record
from this date is `control_battery_v18.py`, the
successor battery resting on synthetic controls alone:
every leg the packs fed (pack-class PASS on a synthetic
pack generated at run time, the v1.6 gap verdicts, the
byte-flip and truncation tamper kinds) is reproduced
without them, and parts 2 and 3 carry over unchanged.
Run whole from `/opt/model-gate/specs/` against the
installed v1.7 file on 2026-12-22: **BATTERY PASS,
59 checks ok / 0 FAIL** (record: hatch
`~/workspace/model-gate-successor-battery-20261222/RECORD.md`).
The v17 battery remains in specs as history; a battery
that cannot run whole is no longer the gate's evidence. A gate change that does not re-run
both control families plus the deferral controls is
UNVERIFIED. The
same gate is folded into fathom as
`scan_model_artifact` (see ai-mcp-mcp-skill-over-mcp-async-drive-fathom).

## Guardrails

- Preconditions: the artefact is a non-GGUF model artefact (GGUF goes to gguf-radar first), the gate is the /opt install of record at its adopted version, and the artefact has not been loaded, served, or used by any agent before the scan.
- Forbidden: loading, serving, or agent-using a FAIL or SUSPICIOUS artefact; deleting a blocked artefact on scan authority alone — quarantine is by move, and sanitize-then-rescan is the only cure path; citing a gate verdict from any copy other than the /opt install of record; claiming battery evidence across versions — a gate change that does not re-run both control families plus the deferral controls is UNVERIFIED.
- Stop conditions: the verdict is FAIL or SUSPICIOUS — the artefact stops at quarantine and nothing downstream proceeds on it; the gate's version or battery state cannot be verified — the scan is not cited until it can.
- user-escalation: un-quarantining an artefact, or adopting a new gate version as the install of record, is the user's act — the lane reports the verdict and the battery evidence, it does not clear its own blocks.

## Outputs

- Artefacts: the gate verdict per artefact (PASS / FAIL / SUSPICIOUS) with its findings, the quarantine move record for any blocked artefact, and — for set-mode directory scans — the schema-identity and split accounting findings.
- Homes: the verdict is cited from the intake record that commissioned the scan; quarantined artefacts live in the quarantine home the move names, never deleted on scan authority.
- Formats: the gate's own verdict output from the /opt install of record, cited with the gate version (v1.8.1) and, where battery state is claimed, the control battery of record and its run record.
- Verification: the verdict reproduces by re-running `python3 /opt/model-gate/bin/model_gate.py PATH` on the same bytes — adjudications are recorded per-sha256 and carry across copies.
- Failure output: the FAIL/SUSPICIOUS verdict with its findings and the quarantine destination — never a load, and never a verdict softened to a warning.