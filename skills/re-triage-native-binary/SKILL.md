---
name: re-triage-native-binary
description: >-
  Triage one arbitrary native binary (ELF or PE) that is not a game
  artefact: identify it, census sections with per-section entropy,
  strings and imports, raise packer/protection flags without answering
  them, take one first decompile with the cheapest adequate engine
  (RetDec, radare2, or the Ghidra route), and close with a hashed
  triage record naming the next route. Use when an unknown native
  binary lands on the estate and the first hour of work must be
  codified, bounded, and evidence-led. Trigger keywords: binary
  triage, unknown ELF, unknown PE, retdec, radare2, first decompile,
  section entropy, import census.
compatibility: Requires primo with RetDec (retdec-git v5.0.r81), radare2 6.2.2, binutils and Ghidra 12.2 installed; work happens in a primo seat on a copy of the subject.
metadata:
  origin_lane: skills-gap-audit-20261231-phase3-re
  content_label: sfw
  generated_from: GRILL-RE.md / GRILL-RE-NTRANCH.md verdicts + primo tooling verified live 2027-01-01
---

# Triage a native binary — first hour, codified

## Scope fence

- One arbitrary native binary, on a **copy**, in a seat. Originals are never modified.
- The subject is **never executed**. Inputs are parsed as data.
- No game-artefact work — that stays with the fathom family. No unpacking (route to `re-identify-and-unpack-packers`), no anti-analysis handling (route to `re-handle-anti-analysis`), no verdict on what the binary *is for* beyond the evidence lines.

## Workflow

1. **Hash and identify.** `sha256sum` the copy; record size. `file`, `readelf -h` / PE header read for format, architecture, entry point, interpreter/linkage.
2. **Section census with entropy.** Section table (`readelf -S` / `objdump -h`); per-section entropy (radare2 `iS` entropy fields or a bounded python entropy pass over section bytes). Flag sections with entropy ≥ 7.2, writable+executable sections, and section-name anomalies — flags are routing signals, not findings.
3. **Strings and imports.** `strings` census (count, encoding split), import/symbol census (`readelf -d`, undefined symbols; PE import table). Record counts, not dumps, in the record.
4. **Protection flags.** Note packer-like section names, entry point in a high-entropy section, TLS callbacks, or anti-analysis imports — and **route**: packer suspicion → RE-4, anti-analysis findings → RE-7, obfuscation shape → RE-6. Do not answer those questions here.
5. **One first decompile, cheapest adequate engine.** RetDec (`retdec-decompiler`) for a fast C-like pass on a small/medium binary; radare2 (`r2 -AA`, `afl`, `pdf` on key functions) for structure; if depth is needed, name the Ghidra route (`re-ghidra-headless-workflow`) as the next step instead of improvising it here.
6. **Close with the triage record.** Subject hash, format/arch, section table with entropy, strings/import counts, every flag raised with its evidence line, the decompile artefact path + engine + version, and one named next route. A record without hashes and a next route is not finished.

## Failure modes

- Entropy or strings presented as identification — they are signals; identification comes from headers, imports, and structure.
- Running the subject "to see what it does" — never in this skill; dynamic work is a separate commission in the isolated seat.

