---
name: game-re-census-cubism-moc3-legacy
description: >-
  Census Live2D Cubism .moc3 binaries of versions 2, 3 and 4 — the legacy
  moc3 versions fathom's census_cubism_model refused before the 2026-12-20
  fill ("moc3 version 3 is not implemented (supported: 5)"). The core
  offset-table layout (count info at entry 0, canvas at entry 1, part IDs
  at entry 3, drawable IDs at entry 33, parameter IDs at entry 50,
  parameter ranges at entries 51-53) is shared with version 5 and is
  verified empirically, never assumed: derive it per corpus against the
  models' own .cdi3.json records before trusting a count. Use when a
  holding ships .moc3 files whose version byte is 2, 3 or 4, or when
  census_cubism_model refuses a model on its version.
compatibility: Requires fathom's census_cubism_model on primo or the stdlib-Python moc3_probe.py, and the holding's sibling .cdi3.json records where shipped, for the cross-check leg.
metadata:
---

# Cubism moc3 legacy-version census (v2/v3/v4)

## Identify before censusing
- `.moc3` magic `MOC3`; byte 4 is the version, byte 5 the byte-order flag
  (0 = little-endian; anything else fails closed).
- The offset table starts at byte 64; entry 0 points at the count-info
  table, so `entry_count = (count_info_offset - 64) / 4`. Shipped legacy
  files in the proving corpus carry 480 entries.

## The verified core layout (proving corpus: Hypnosis Knight-Princess
v1.02, 110 models — 12 v2 / 81 v3 / 17 v4, 2026-12-20)
- Count-info fields 0..7 = parts, deformers, warp deformers, rotation
  deformers, drawables, parameters, part keyforms, drawable keyforms.
  Internal identity: deformers == warp + rotation (held on all 110).
- Canvas at entry 1 (5 f32: pixels-per-unit, origin x/y, width, height) —
  sane on 110/110.
- ID tables at entries 3 (parts), 33 (drawables), 50 (parameters):
  64-byte slots, NUL-terminated ASCII. First IDs matched the sibling
  cdi3 records on 99/102 parseable models.
- Parameter ranges at entries 51 (maxima), 52 (minima), 53 (defaults):
  finite with min <= default <= max on 110/110.

## Cross-check against cdi3 — and what a mismatch means
- Sum cdi3 Parts / Parameters over the corpus and compare with the moc3
  count fields 0 / 5. Proving corpus: the cdi3 sums are 1,647 parts /
  4,276 parameters; the moc3 count-field sums over the same 102
  parseable models are 1,641 parts / 4,279 parameters. The two sums do
  NOT agree — the difference is exactly the per-model delta
  distribution below (parts −1 on 9 models, +1 on 3; parameters +1 on
  3). Any text claiming the sums are equal is wrong; the deltas are
  the record. (Corrected 2026-12-23, between-games pass: the earlier
  "in both the cdi3 sum and the #385 census of record" sentence
  asserted equal sums the bundle-56 drive disproved by reproducing
  both the cdi3 sums and the delta distribution exactly.)
- Per model, exact agreement is NOT guaranteed: parts were exact on
  90/102 parseable records, off by one slot in either direction on the
  rest (a part present in one table only, or an inserted slot shifting
  the ID order); parameters exact on 99/102. **The moc3's own tables are
  the census of record; the cdi3 is the cross-check.** Report the delta
  distribution, never force agreement.
- Some cdi3 files are not JSON at all (6/108 in the proving corpus —
  binary content under a .cdi3.json name) and some models ship no cdi3
  (2/110). Count them; do not fail the census over them.

## What stays version-5-only
The extended sections — deformer table, parameter bindings, drawable
geometry, draw-order groups, parent indices, and the extended count
fields past field 7 — are verified for version 5 only. On legacy
versions record them as **unrecorded**; never parse them by analogy.

## Fathom home
`census_cubism_model` in fathom's `crates/fathom-native/src/cubism.rs`
implements this fill: versions 2-5 accepted, core census on all,
extended sections gated to version 5. Instrument of derivation:
`moc3_probe.py` (stdlib Python; Hypnosis Night Princess lane seat,
primo `~/.local/share/pax/pixelart-hypnosis-night-princess-20261220/`,
copy in the lane's hatch `tools/`). Gate for any new corpus: re-run the
probe and re-derive the delta distribution before citing counts.

## Guardrails

- Preconditions: the .moc3 magic and version byte are read first; a byte-order flag other than little-endian fails closed.
- Forbidden: parsing the version-5-only extended sections by analogy on legacy versions — they are recorded as unrecorded; forcing cdi3 and moc3 sums to agree; failing a census over a missing or non-JSON cdi3.
- Stop conditions: the derived layout does not reproduce against the corpus's own cdi3 records — re-derive per corpus with the probe before any count is cited.
- user-escalation: none in the census itself; extending the parser past the verified core layout is a fathom change, gated separately.

## Outputs

- The per-model core census (counts, canvas, part/drawable/parameter IDs, parameter ranges) from the moc3's own tables — the census of record.
- The cdi3 cross-check with its per-model delta distribution (parts and parameters), and the counts of non-JSON and missing cdi3 files.
- Verification: the internal identity deformers == warp + rotation, finite ranges with min <= default <= max, and first IDs matched against sibling cdi3 records. Failure output: the delta or identity failure named per model, never an adjusted count.
