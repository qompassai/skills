---
name: game-re-playable-mv-rebuild
description: >-
  Rebuild an RPG Maker MV title as a playable clean-room native build
  from its extracted event corpus: convert the MV data layer (System,
  MapInfos, all MapNNN, CommonEvents) into a content pack, interpret
  the full event-command set (text 101/401, scrolling text 105/405,
  choices 102/402/403/404, conditionals 111/411/412, loops 112/113/413,
  switches/variables/self-switches 121/122/123, transfer 201, pictures
  231/235, common events 117) in an project-authored std-only Rust
  player, cross-build Linux/Windows/Android, and pass the native-Linux
  play gate (real launch path, pty-driven session, story dialogue and
  a transfer in the transcript). Use after game-re-extract-rpgmaker-mv
  (or a fathom MV extraction of record) has closed the extraction
  classes for an MV title and a mechanism-only build is not enough.
  Instrument of record: the exploited-innocence lane's converter +
  interpreter (primo seat
  ~/.local/share/pax/pixelart-exploited-innocence-20261220/{convert.py,build/}).
compatibility: Requires Rust (edition 2024, std-only) for the player, Python 3 stdlib for the converter, the mingw linker for the Windows target, and cargo-ndk with an installed Android NDK for the Android target; the play gate runs natively on Linux.
metadata:
---

# Playable MV rebuild — clean-room event-corpus interpreter

## When this applies

The title is RPG Maker MV, extraction is closed (images/audio
decrypted and verified, dialogue dumped, event census taken), and the
completeness contract demands a build that **plays the game's own
data**, not a mechanism model of it. A mechanism build (state-machine
toy over measured rules) does not satisfy this skill's gate.

## Procedure

1. **Convert, don't re-author.** A seat converter (stdlib Python)
   reads the original's `www/data/` read-only and emits one content
   pack (`content.json`): System (title, start map/pos, switch and
   variable names, party), every map (name from MapInfos, size, tile
   array, events with pages — conditions + full command lists), and
   common events. Command records keep `{code, indent, parameters}`
   verbatim. Gate: pack census reconciles with the extraction census
   (maps, events, pages, messages, text lines, choice sets).
2. **Interpret MV semantics in project code.** Std-only Rust (edition
   2024), own JSON parser, no original JS. Required semantics:
   - Page selection: last page whose conditions hold (switches,
     variable ≥, self-switch, item, actor).
   - 101+401 text blocks and 105+405 scrolling text, both advancing
     on player input.
   - 102 choices: branch via the following 402/403 markers at the
     same indent, terminating at 404.
   - 111 conditionals: false skips to 411 (else) or past 412 at the
     same indent; falling through the true branch, 411 skips past
     its 412. (411 count can be far below 111 count — most MV
     conditionals have no else; the skip must handle both.)
   - 112/413 loops with 113 break; 118/119 labels; 115 exit;
     117 common events as a call stack.
   - 121/122/123 state ops with MV operand semantics; 125 gold;
     126–128 items; 201 transfer (then run the new map's autorun
     pages and switch-triggered parallel common events).
   - 231/235 pictures resolve against the decrypted asset tree and
     are counted shown/missing — never silently dropped.
   - Unimplemented codes (move routes 205/505, script 355/655,
     plugin 356) are counted in stats, not hidden.
   - A command budget per event aborts a runaway loop loudly.
3. **Unit gates before content gates.** Interpreter tests on
   synthetic lists: variable ops + conditional both branches,
   choice branching, switch+transfer, picture accounting, scrolling
   text. Then a content-integrity test against the real pack (map /
   event / command counts asserted) behind an env-var path so CI
   without the pack still passes.
4. **Three-target build.** Linux native (the play target);
   `x86_64-pc-windows-gnu` via the mingw linker; Android
   `aarch64-linux-android` via cargo-ndk against the installed NDK.
   Record `file` output and sha256 for each artefact. An Android
   ELF is a build proof, not an APK — say so in the residual line
   if no APK was packaged.
5. **Native play gate (the final gate).** Launch the Linux binary
   through its real interactive path under a pty, drive it with
   timed input (advance text, move, interact, read state, quit),
   and keep the transcript as evidence. The transcript must show:
   the title, opening dialogue rendered from the game's own data,
   at least one map transfer, movement to distinct tiles, and the
   calendar/state variables the game's own events set. A smoke
   harness or `--script` replay does not count.

## Pitfalls (each paid for once)

- Counting commands: MV text lines (401) sit inside the 101 block —
  a census that consumes them while walking will undercount the
  corpus by exactly the text-line count. Reconcile totals both ways.
- 411-as-noop: treating Else as a no-op executes the else branch
  after every true branch.
- The opening of many MV titles is a scrolling-text map (105/405),
  not 101/401 — without 105 support the game appears to start
  silently and transfers immediately.
- Broker queues: a decrypt+census pass over a ~1.6 GB MV tree is
  seconds of CPU and tens of MB RSS — measure before declaring it
  heavy; if a brokered attempt is starved by global serialization,
  record the attempts and the measured footprint in the closure.

## Provenance

Authored in the Exploited Innocence full-RE lane, 2026-12-20
(hatch `~/workspace/pixel-art-re-20261220/exploited-innocence/CLOSURE.md`):
59 maps / 772 events / 81,540 commands interpreted; 8/8 unit tests
+ content-integrity gate; Linux/Windows/Android builds; two pty
play transcripts with the opening story beats played natively.

<!-- signature slot: unsigned -->

## Guardrails

- Preconditions: extraction is closed for the title (images/audio decrypted and verified, dialogue dumped, event census taken) and the converter reads the original's www/data/ read-only.
- Forbidden: re-authoring content the converter can carry verbatim; implementing the player in the original's JS or with non-std dependencies; counting a mechanism model, smoke harness, or --script replay as the play gate; silently dropping unimplemented command codes (205/505, 355/655, 356) instead of counting them in stats.
- Stop conditions: the content pack's census does not reconcile with the extraction census (maps, events, pages, messages, text lines, choice sets) — the build does not proceed on an unreconciled pack.
- user-escalation: none in the build itself; the user's own play remains his verdict when he chooses it and is never a progression blocker.

## Outputs

- The content pack (content.json) emitted by the converter, and the project Rust player's builds for Linux, Windows (x86_64-pc-windows-gnu), and Android (aarch64-linux-android), each recorded with file output and sha256 — an Android ELF is reported as a build proof, not an APK.
- The native-Linux play transcript: title, opening dialogue from the game's own data, at least one map transfer, movement to distinct tiles, and the state the game's own events set.
- Verification: interpreter unit gates on synthetic lists, the content-integrity test against the real pack, and the pty play gate itself. Failure output: the reconciliation gap or the missing transcript element named in the residual line — never a gate claimed from a replay.
