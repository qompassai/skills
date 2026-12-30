---
name: game-re-read-mhy1-payload
description: >
  Read miHoYo mhy1 .blk containers end-to-end via fathom tools:
  inspect_mhy1_container (index census, accounting verdicts),
  decode_mhy1_payload (payload stage: Oodle Kraken / Mermaid-Selkie /
  Leviathan decompressors in crates/fathom-native/src/kraken.rs, no oracle in
  the loop), and the seam handing decoded bundles to census_unityfs_clips as
  in-memory sources. Covers container anatomy (concatenated sub-containers,
  AES-128 + RC4-variant header transform, Oodle-coded index segment, entry
  tiling over uncompressed space, independent 128 KiB payload blocks with
  self-describing headers), per-block accounting, named-refusal discipline,
  and differential-gate method (ooz: oracle of record, never a dependency).
  Use when meeting a .blk / mhy0 / mhy1 artefact, needing bundle payloads from
  a container, or extending the mhy1 reader/codecs. Trigger keywords: mhy1,
  mhy0, blk container, decode_mhy1_payload, inspect_mhy1_container, kraken,
  mermaid, selkie, leviathan, oodle, mihoyo container, zzz blocks.
metadata:
  origin_lane: qompassai
  evidence:
    strength: independent
    supporting-families: 3
    maturity: corroborated
  content_label: sfw
---


# mhy1 Payload Rung — the project .blk reader

## Purpose

miHoYo titles (ZZZ is the proven population) ship their Unity
bundles inside `.blk` containers whose headers and index segments
are cipher-transformed and whose payload blocks are Oodle-coded.
Until this rung landed, that protection blocked every downstream
project reader: no index, no bundles, no clips. The rung is three
landed stages on fathom main, each gated differentially before the
next was commissioned:

| Stage | Tool | What it proves |
| --- | --- | --- |
| D1 index decode | `inspect_mhy1_container` | header transform + index segment fully derived; whole-file accounting verdicts |
| RE2 payload, Kraken | `decode_mhy1_payload` | project Kraken decompressor; per-block accounting; the oracle removed from the decode path |
| RE2b payload, all codecs | (same tool) | project Mermaid/Selkie + Leviathan; every block in the gate populations byte-identical to the oracle |

Records of record: D1
`~/workspace/fathom-mhy1-rung-20261215/RECORD.md` (seal `2f706e6c…`)
plus the programme record
`~/workspace/zzz-re-programme-20261215/d1-mhy1-payload/RECORD.md`;
the flag cure
`~/workspace/fathom-mhy1-flag-cure-20261215/RECORD.md` (seal
`ae05ef44…`); RE2
`~/workspace/fathom-mhy1-payload-20261216/RECORD.md` (seal
`c08b0c6a…`); RE2b
`~/workspace/fathom-mhy1-codecs-20261216/RECORD.md` (seal
`3f365730…`). All of it is landed: fathom main `579f016`, full
profile **290 tools** (doctor: 289 available + 1 not_implemented),
verified on the /opt install 2026-12-16 (see ai-mcp-mcp-skill-over-mcp-async-drive-fathom for the
handshake discipline — protocol `2026-07-28`, `_meta` on every
request; re-probe before citing any count).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-re-read-mhy1-payload/SKILL.md (~4410 est. tokens)
