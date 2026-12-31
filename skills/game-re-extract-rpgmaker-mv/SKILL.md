---
name: game-re-extract-rpgmaker-mv
description: >-
  Extract an RPG Maker MV (NW.js) holding in full: census of the www/
  layout, database table census, reconciled {KEY}-indirection dialogue
  walk, retained RPGMV fake-header decryption of .rpgmvp/.rpgmvo with
  restored-signature validation (the route that closes fathom's
  census_audio_tree 0-file gap on encrypted MV audio), and structural
  analysis of opaque Stamp.json-class blobs. Use when a holding shows
  Game.exe + nw.dll, www/js/rpg_core.js with an MV version, www/data/
  System.json with hasEncryptedImages/hasEncryptedAudio and an
  encryptionKey, and .rpgmvp/.rpgmvo assets. Instrument: mv_extract.py
  (stdlib Python, census / dialogue / decrypt / stamp modes) authored in
  the Cowgirl Maid Milk Cafe full-RE lane (hatch
  ~/workspace/pixel-art-re-20261220/cowgirl-maid-milk-cafe/tools/).
compatibility: Requires Python 3 (stdlib only) for mv_extract.py, the holding's www/data/System.json encryptionKey for the decrypt mode, and node with the holding's own www/js/libs/lz-string.js for the Stamp.json lz-string route.
metadata:
---

# RPG Maker MV full extraction

## Identify before extracting
MV != MZ: MV keeps data under `www/data/`, assets under `www/img` and
`www/audio` with encrypted extensions `.rpgmvp` / `.rpgmvo`, core scripts
`www/js/rpg_*.js`, and text externalised through DKTools_Localization
`{KEY}` references resolved from `www/locales/<lang>/` tables. Confirm:
`Utils.RPGMAKER_VERSION` in `www/js/rpg_core.js`, System.json encryption
flags true + `encryptionKey` present.

## Procedure
1. **Pin the archive first**: sha256 the untouched archive; extract to a
   seat copy only — originals are never a work surface.
2. **Census** (`mv_extract.py census <tree>`): file census by extension,
   System.json switch/variable slots + encryption flags, database table
   row counts, map/event/page counts, the full event-command histogram,
   and per-language locale file/key counts. Cross-check the extracted
   file count against the archive's own listing — they must match.
3. **Dialogue** (`mv_extract.py dialogue <tree>`): walk code 101/401/102
   across Map*.json event pages + CommonEvents.json. Counts reconcile
   against the raw command walk in the same run; a mismatch fails the
   run (rc=1). Remember the walk counts `{KEY}` references — resolved
   text volume is the locale-table key census from step 2.
4. **Decrypt** (`mv_extract.py decrypt <tree> --out <seat-out>`): verify
   the 16-byte RPGMV fake header per file, strip it, XOR the first 16
   body bytes with the System.json key bytes, then validate the restored
   signature (PNG magic for images, `OggS` for audio) before retaining
   the file. This is the proving route for the fathom gap: fathom's
   header census returned 0 files on `.rpgmvo` because it does not
   recognise the encrypted extension. Failures are counted, never
   silently skipped or passed through; any failure makes rc=1.
5. **Audio census by headers only** unless the lane's orders say
   otherwise; decrypted audio is retained in-seat, never played by the
   instrument.
6. **Stamp blobs** (`mv_extract.py stamp <file>`): an MV `Stamp.json`
   may not be JSON at all. Report size, sha256, JSON validity, base64
   decode, zlib/gzip/raw-deflate attempts on the decoded bytes, entropy,
   and printable-string census. If those fail (full-entropy decoded
   bytes, no magic), the proven next route is **lz-string**: MV saves
   and DKTools-family data are lz-string-compressed, and the holding
   bundles the codec itself — run `decompressFromBase64` from the
   holding's own `www/js/libs/lz-string.js` under node (absolute path
   in `require`), then `JSON.parse` the result. Proven on this lane's
   holding: 310,792 B blob -> 1,854,330 chars of JSON, a filesystem
   manifest of the whole `www/` tree (top-level keys = the www/
   directories plus `save` with 24 entries). Report structure only —
   never guess a schema the bytes do not prove.

## Gates
- Census file count == archive listing count.
- Dialogue extracted messages == raw code-101 count in the same run.
- Decrypt: ok + failed == encrypted file count, per class (images and
  audio separately); every retained file carries a valid restored
  signature.
- A known-plaintext fixture round-trip (encrypt -> decrypt ->
  byte-identical, plus a bad-header file counted as failed) passes
  before the instrument is trusted on a holding.

## Provenance
Authored 2026-12-20 in the Cowgirl Maid Milk Cafe full-RE lane against
the gaps recorded in that title's cleanroom RECORD §2/§5 (fathom
`census_audio_tree` returned 0 on encrypted MV audio; `Stamp.json`
recorded as an uncovered sub-format; no decrypted tree retained).
Fixture-validated on hatch (census exact, dialogue reconciled,
decrypt round-trip byte-identical, bad-header counted failed, stamp
zlib chain recovered). Fleet home of record for the instrument class
is fathom; this skill carries the procedure until the fathom MV
decrypt rung lands.

## Outputs

- The census record (file census, System.json slots and flags, database row counts, event-command histogram, locale key counts), the reconciled dialogue walk with its {KEY} counts, the decrypted image/audio tree in the seat output with restored signatures validated, and the Stamp-blob structural report where one is present.
- Verification: census file count == archive listing count; dialogue messages == raw code-101 count in the same run; decrypt ok + failed == encrypted count per class with every retained file's signature valid. Failure output: the failed-file counts and rc=1 — a failure is counted and reported, never skipped or passed through.
