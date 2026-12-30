# Curation manifest — schema and gate record

## captured-curation/1 (the spec)

Canonical JSON, sorted keys; SHA-256 over the canonical bytes is
the spec's citation hash.

- `schema`: `"captured-curation/1"`
- `spec_id`, `consumer`, `artefact_class`
- `cell`: `{width, height}`
- `source`: `{kind: "frame-sequence", frames: [file, ...]}` or
  `{kind: "tileset", tileset: {file, playback: [tile-index, ...]}}`
- `keyframes`: [source index / playback position, ...]
- `target_count`: integer or null
- `loop`: `{intended: bool, closure_bar: number}` (bar defaults to
  0.05 when omitted; the manifest records the bar actually used)
- `sub_anims`: `[{name, start, end}, ...]` over output indices
- `residual`: what the curation does not decide

## curation-manifest/1 (the output)

Written by `scripts/curate_sequence.py` as canonical JSON:

- `spec_id`, `spec_sha256`, `consumer`, `artefact_class`, `cell`
- `source`: for a sequence, `{kind, frames: [{file, sha256}]}`
  (hashes over the source files); for a tileset, `{kind, file,
  sha256, tile_count, playback}`
- `source_frame_count` — the expanded frame count (playback length
  for a tileset)
- `keyframes`, `target_count` — as specified
- `selection[]`: `output_index`, `source_index` (the frame's
  position for a sequence; the **tile index** for a tileset — a
  repeated tile reports the same index at each appearance),
  `source_position` (position in the expanded sequence),
  `keyframe`, `endpoint`, `sha256` (pixel-content hash: mode +
  size + raw RGBA bytes)
- `loop_closure`: `intended`, `bar`, `first_output_index`,
  `last_output_index`, `first_sha256`, `last_sha256`, `mask_diff`,
  `colour_diff`, `closure_error`, `verdict`
  (`PASS` / `FAIL` / `not-applicable`)
- `sub_anims` — as specified, validated against the output length
- `colour_set_digest_inputs`, `colour_set_digest_outputs`,
  `colours_dropped_by_thinning`
- on a CC-4 refusal only: `refusal: {failure_class, message}`, and
  no `frames/` directory is emitted

## Gate record (construction proof, 2026-12-27)

`tests/test_curate_sequence.py`, 9 tests, all passing
(`python3 -m unittest discover -s tests`):

- planted non-looping sequence (dot marching 0→12 px, endpoints
  disjoint) → CC-4 refusal, manifest verdict FAIL, no frames;
- planted looping sequence (pendulum, endpoints identical) →
  PASS at closure_error exactly 0.0;
- the same non-looping material with `intended: false` → measured,
  verdict `not-applicable`, frames emitted;
- thinning 16 → 6 with keyframes {3, 11} → selection holds
  {0, 3, 11, 15} + two bisection fills, keyframe flags exact,
  closure read on the thinned endpoints;
- tiles-as-frames: 2×2 tileset, playback [0,1,2,1,0] → 5 frames,
  repeat positions hash-equal, manifest source_index = tile index;
- twin runs → byte-identical manifests;
- CC-1 (8×8 frame in a 16×16 spec), CC-2 (target 3 < mandatory 5),
  CC-3 (keyframe 99) each refuse by name.

## Refusal wording (shapes the tool emits)

- `curation refused [CC-1]: frame <file> is <w>x<h>, cell is <W>x<H>; frames are never resampled to fit`
- `curation refused [CC-2]: target_count <n> is below the mandatory set (endpoints + keyframes = [...]); ...`
- `curation refused [CC-3]: keyframe <k> names no source frame (source holds <n>)`
- `curation refused [CC-4]: loop-closure gate: closure_error <e> exceeds the spec bar <b> on an intended loop; curated frames withheld`
- `curation refused [CC-5]: sequence source declares no explicit ordered frames list; ...`
