---
name: re-decompile-dotnet-ilspy
description: >-
  Decompile an arbitrary stock .NET assembly (non-Unity) with the
  estate's ILSpy of record: classify first, run ilspycmd in the
  foreground from its estate path, verify the output tree (file count
  and bytes) before citing it, run the typedef-completeness
  cross-check, and record assemblies/files/lines with the subject
  hash. Use when a managed artefact that is not a Unity title needs
  full decompilation, per the estate's decompile-before-ruling
  doctrine. Trigger keywords: ilspy, ilspycmd, decompile dotnet,
  .NET assembly decompile, CIL recovery, managed artefact.
compatibility: Requires primo with ilspycmd 11.3.0.10298 at primo ~/.local/bin/ilspycmd, prefix `~/.local/lib/ilspycmd/` on primo.
metadata:
  origin_lane: skills-gap-audit-20261231-phase3-re
  content_label: sfw
  generated_from: GRILL-RE.md / GRILL-RE-NTRANCH.md verdicts + primo tooling verified live 2027-01-01
---

# Decompile a stock .NET assembly with ILSpy

## Scope fence

- Stock managed .NET only. IL2CPP and packed/protected metadata are **exits**, not cases: they route to the fathom packed-metadata / protected-Unity skills.
- The subject is never executed.
- Obfuscated names are *reported* (counts, examples by hash/locator), never renamed by invention.

## Workflow

1. **Classify first.** Run the managed-code inventory route (fathom `inspect_managed_assembly`) or an equivalent ECMA-335 census: confirm the artefact is stock managed (not NativeAOT, not IL2CPP companions present). A native or IL2CPP finding exits to its own route.
2. **Decompile in the foreground.** Run primo `~/.local/bin/ilspycmd` (11.3.0.10298) on the copy, foreground, to a named output directory in the seat. No background-and-assume: the run's exit and output are observed.
3. **Verify the output tree before citing it.** File count and total bytes of the emitted `.cs` tree on disk. An empty or partial tree is a failed decompile, whatever the tool printed.
4. **Typedef-completeness cross-check.** Reconcile decompiled type count against the assembly's TypeDef table count from the classification census. A shortfall is reported with its size, not smoothed over.
5. **Obfuscation note.** If names are scrambled, report the scrambled-name census (counts; examples cited by file/line locator) — recovery of names is not this skill's claim.
6. **Record.** Subject hash, ilspycmd version, assemblies decompiled, output file count + bytes + line count, typedef cross-check result.

## Failure modes

- Citing decompiled code from an unverified tree.
- Treating an IL2CPP GameAssembly as a stock assembly because it is a PE with a CLR-looking header — classification decides, not appearance.

