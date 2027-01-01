---
name: re-identify-and-unpack-packers
description: >-
  Identify a packer on a copy of a binary — signature scan, section
  name vs content divergence, per-section entropy, entry-point
  section check — and, only on a positive identification, run the
  matching standard unpack control (upx -t/-d on the copy, or
  retdec-unpacker) and verify the unpacked output before any
  downstream route touches it. A negative or impersonation finding is
  a first-class result with its evidence lines. Use when triage
  raises packer flags. Trigger keywords: packer, UPX, unpack,
  retdec-unpacker, packed binary, section impersonation.
compatibility: Requires primo with retdec-unpacker (retdec-git v5.0.r81); primo has no upx package — a stock UPX control binary is fetched/run in-seat only as the ZZZ D5 lane proved, and is named as such in the record.
metadata:
  origin_lane: skills-gap-audit-20261231-phase3-re
  content_label: sfw
  generated_from: GRILL-RE.md / GRILL-RE-NTRANCH.md verdicts + primo tooling verified live 2027-01-01
---

# Identify and unpack packers — evidence first, control second

Codifies the ZZZ D5 lane method (2026-12): a section *impersonating* a packer (UPX-like name, zero `UPX!` magic in 576,775,472 B, entry point never entering the section) is the false-positive class this skill exists to settle cheaply.

## Scope fence

- Identification and standard unpacking of **known** packers only. Custom/protection runtimes route to `re-analyze-obfuscation` / `re-handle-anti-analysis`, never forced here.
- Originals are never unpacked in place — copies only.
- No execution of the packed subject to "let it unpack itself". That is a dynamic-analysis commission, not this skill.

## Workflow

1. **Signature scan.** Search the copy for the common packer magics/names (UPX `UPX!`, and the standard signature set) across the whole file, recording offsets and counts — including a zero count, which is evidence.
2. **Name vs content divergence.** For each packer-named section: does its content carry the packer's structures, or something else (e.g. a relocated runtime-function table)? Divergence is the impersonation signal.
3. **Per-section entropy + entry-point check.** Entropy per section; which section the entry point actually enters. A packer stub the entry point never enters is not the packer at work.
4. **Verdict before control.** Positive identification requires converging evidence (signature + structure + entry point). Anything less is recorded as negative or impersonation, with its evidence lines — a first-class result.
5. **Unpack only on positive ID.** Run the matching control on the copy: `upx -t` then `upx -d` (stock UPX control in-seat; primo has no upx package — name that in the record), or `retdec-unpacker` for its supported classes.
6. **Verify the output.** Hash, section table, and entry point of the unpacked copy are recorded and sane before any downstream route touches it. An unverified unpack is not handed on.

## Failure modes

- Declaring "UPX-packed" from a section name alone — the D5 case is the standing counterexample.
- Skipping the test pass (`upx -t`) and unpacking an original.

