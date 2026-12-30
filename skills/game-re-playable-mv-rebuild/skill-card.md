# Skill card — game-re-playable-mv-rebuild

- **Name:** game-re-playable-mv-rebuild
- **ID:** SK-0680
- **What it does:** Turns an extracted RPG Maker MV event corpus into
  a playable clean-room native build — content-pack conversion, a
  std-only Rust MV event interpreter, three-target builds, and the
  pty-driven native-Linux play gate.
- **Use when:** MV extraction is closed and the completeness contract
  requires a build that plays the game's own data (not a mechanism
  model).
- **Not for:** extraction itself (game-re-extract-rpgmaker-mv /
  fathom MV rungs), NW.js repackaging (fathom convert skill), MZ
  titles (MZ data layout differs; untested here).
- **Evidence of record:** Exploited Innocence lane, 2026-12-20 —
  59 maps / 772 events / 81,540 commands; 8/8 unit tests +
  content-integrity gate; Linux/Windows/Android artefacts with
  sha256 in the closure; two native play transcripts.
- **Trust:** unrated (no strongly verified outcome recorded yet).
- **Signature:** unsigned.
