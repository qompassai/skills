---
name: game-re-extract-rpgmaker-mz
description: >-
  Extract an RPG Maker MZ (NW.js) holding in full: plain-JSON data layer,
  event-command census, reconciled dialogue extraction, and RPGMV
  fake-header asset decryption — the MZ route that fathom's MV-data rung
  refuses (it serves only the MV compressed-data layout). Use when a
  holding shows Game.exe + nw.dll, data/System.json with
  hasEncryptedImages/hasEncryptedAudio, .png_/.ogg_ assets, and
  js/rmmz_*.js core scripts. Instrument: mz_extract.py (stdlib Python,
  census / dialogue / decrypt modes) authored in the Sakurako lane
  (hatch ~/workspace/pixel-art-re-20261220/sakurakos-cuckolding-tale/tools/).
compatibility: Requires Python 3 (stdlib only) for mz_extract.py and the holding's data/System.json encryptionKey for the decrypt mode.
metadata:
---

# RPG Maker MZ full extraction

## Identify before extracting
MZ ≠ MV: MZ data is **plain JSON** under `data/` (Maps, CommonEvents,
System.json); MV's compressed layout is a different target. Confirm:
`package.json` name `rmmz-game`, `js/rmmz_core.js` present, System.json
`encryptionKey` + encryption flags true, assets carry the 16-byte `RPGMV`
fake header with `_`-suffixed extensions (`.png_`, `.ogg_`).

## Procedure
1. **Pin the archive first**: sha256 the untouched archive; extract to a
   seat copy only — originals are never a work surface.
2. **Census** (`mz_extract.py census <tree>`): file census by class,
   System.json switch/variable slot counts, map/tile/event counts, and the
   full event-command histogram. Cross-check the file count against the
   archive's own listing — they must match exactly.
3. **Dialogue** (`mz_extract.py dialogue <tree>`): walk code 101/401/102
   across Map*.json event pages + CommonEvents.json. The run reconciles
   extracted message count against the raw 101 count in the same pass;
   a mismatch fails the run (rc=1). Never report dialogue counts from
   only one walk. **Grouping rule (instrument v2):** a message is
   counted at every code-101 window, including windows with zero 401
   lines (face/name-only windows); 401 lines append to the open
   window, and a new 101 (or the end of the command list) flushes it.
   v1 flushed only text-bearing windows and undercounted titles that
   use face/name-only windows (38,686 vs the true 48,694 on Hypnosis
   Night Princess). 401 lines with no open window are orphans: they
   count in the raw 401 total, never in grouped messages.
4. **Decrypt** (`mz_extract.py decrypt <tree> --out <seat-out>`): verify
   the fake header per file, strip it, XOR the first 16 body bytes with
   the System.json key bytes. Files failing the header check are counted
   as failures, never silently skipped or passed through.
5. **Audio census by headers only** unless the lane's orders say
   otherwise: durations from the final Ogg page granule ÷ sample rate.

## Gates
- Census file count == archive listing count.
- Dialogue extracted messages == raw code-101 count; text lines == raw
  code-401 count is reported alongside.
- Decrypt: decrypted + failed == encrypted file count; a known-plaintext
  fixture round-trip (encrypt → decrypt → byte-identical) passes before
  the instrument is trusted on a holding.

## Provenance
Authored 2026-12-20 in the Sakurako's Cuckolding Tale Ver2.0 full-RE lane
against the gap recorded in that title's cleanroom RECORD §8 D2
(fathom `extract_rpgmaker_mv_data` rc=1 `unsupported_target` on MZ).
Fixture-validated on hatch (census exact, dialogue reconciled 2/2,
decrypt round-trip byte-identical, bad-header file counted failed).
Fleet home of record for the instrument class is fathom; this skill
carries the procedure until the fathom MZ rung lands.

**Amendment 2026-12-23 (Hypnosis Night Princess closure lane):** the
v2 dialogue-grouping rule is now stated in step 3 — the fix was made
in that title's lane (2026-12-20) and is what reconciled its dialogue
census (48,694 messages == raw 101 count), but the skill text had not
carried it. The fathom MZ rung has since landed (`extract_rpgmaker_mz_data`
on fathom main, deployed in fathom 0.11.0 on 2026-12-22), so the
closing sentence above stands as its period record. Registry note:
this skill is registered as **SK-0671** (the SK-0670 number claimed
by the Sakurako lane went to another skill in the registry build —
the collision the Hypnosis CLOSURE named).

## Outputs

- The census record (file census, System.json slot counts, map/tile/event counts, event-command histogram), the dialogue extraction reconciled under the v2 grouping rule, and the decrypted asset tree in the seat output.
- Verification: census file count == archive listing count; grouped messages == raw code-101 count with the raw 401 total reported alongside; decrypted + failed == encrypted file count. Failure output: the failed-file count and rc=1 on a reconciliation mismatch — never a silently skipped file or an unreconciled total.
