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
  content_label: sfw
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


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/models-gate-run/SKILL.md (~2412 est. tokens)
