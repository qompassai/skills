# Documented basis

Primary sources the procedure in `SKILL.md` rests on, as recorded in
the skill's own text. `SKILL.md` prints no `https://` URL; its source
is recorded in the provenance comment at the top of the file.

## External sources

- **NVIDIA skill `nemo-mbridge-perf-sequence-packing`**
  (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43) —
  the source skill this one was adapted from, per the provenance
  comment in `SKILL.md`. The per-skill licence was not visible in the
  portion reviewed; the repo-level Apache-2.0 (code) / CC-BY-4.0
  (docs) applies. The method was re-authored framework-agnostically.

## Internal basis (named in `SKILL.md`)

- The skill's own measurement and verification procedure is the
  operative basis: the padding-waste histogram against the training
  length with the ~10% stop threshold (§ "Why, measured first"), the
  attention-separation requirements (§ "Correctness is the whole
  game"), and the packed-vs-unpacked per-token loss verification with
  its stated fp32 tolerance — atol 1e-6 and rtol 1e-4 — before any
  throughput claim (§ "Verification (before any perf claim)").
- Named mechanisms the procedure relies on: position_ids reset per
  packed sequence, block-diagonal attention / proper attention
  masking, and the FlashAttention varlen path where the framework
  supports it.
