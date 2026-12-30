# Project intake notes — mojo-python-interop

Project-authored file. It is NOT part of the upstream skill; the upstream SKILL.md in this bundle is copied verbatim and is never edited by the project. These notes record provenance, the staged-vs-mirror delta found at build time, assessment, and flags.

## Provenance

- Upstream repository: github.com/modular/skills (Modular).
- Upstream path: `mojo-python-interop/` (SKILL.md).
- Version intaken: repo HEAD `67c90131e0fecec54add19e7a1952d37509c6bf9`.
- Licence: **Apache License 2.0 with LLVM Exceptions** (repo-root LICENSE). A copy is banked in this bundle as `LICENSE`.
- Intake: skills.sh batch 7, user commission 2026-12-19 19:05 PT; staging by the main agent's own hand under the user approval of 2026-12-19 19:11 PT (hatch `~/workspace/skill-batch7-20261219/` — FETCH-mojo-python-interop.md, REVIEW-mojo-python-interop.md, BATCH7-RECORD.md).
- Payload check (at evaluation): prose + Mojo/Python code fences only; no scripts bundled; no obfuscation shape. The skill *teaches* `Python.evaluate` as a Mojo API — documented language surface in prose, not a bundled payload; §Flags scopes where that surface may be used. Nothing was executed, imported, or installed at intake or build.
- **Named absence:** the SkillsAdd package listing recorded a `SUMMARY.md` (447 B) beside this skill. The staged source of record carries SKILL.md only, and no SUMMARY.md is in this bundle. Nothing was fabricated to fill the gap; if a future re-pin surfaces the file, it is added verbatim then.

## Delta report — staged text vs the read-of-record mirror (build gate)

The evaluation read this skill in full via the MDSkill full-text mirror (SKILL.md 9,767 B as listed). The staged SKILL.md at the pin above is 9,907 B and was diffed against that read-of-record text at build time (2026-12-19). **A delta was found: the staged revision is newer than the mirror snapshot.** The build was stopped for a full re-read of the staged text, which was performed before registering. Material deltas:

- **Extension-module entry point:** the staged text requires `@export def PyInit_<module_name>() abi(.c) -> PythonObject` — the `abi(.c)` calling convention, with the reason stated (CPython calls it directly across the C boundary, so it cannot `raises`; errors are caught and passed to `abort`). The mirror snapshot's plain `@export def PyInit_<name>()` form is superseded.
- **Kwargs:** the staged text passes kwargs as `StringDict[PythonObject]` (from `std.collections`); the REVIEW's `OwnedKwargsDict` naming reflects the older snapshot.
- **Downcast naming:** the staged text's auto-downcast pattern uses `Pointer[Self, MutUnsafeAnyOrigin]` — the API-fixed exception that the sibling `mojo-syntax` bundle's origin table names explicitly ("a function type an API fixes: the API's type exactly"). This is not a contradiction between the bundles; it is the named exception case.
- The load-bearing claims the REVIEW verified are unchanged at this pin: `from std.python import ...` (the unprefixed form is in the WRONG column), keyword-only `py=` conversion for PythonObject→Mojo (Bool the positional exception), `ConvertibleToPython` auto-conversion, `PythonModuleBuilder` registration (`def_function`/`add_type`/`def_method`, up to 6 args), `mojo build --emit shared-lib`, `mojo.importer` auto-compilation, and the shared-library no-`main()` rejection.

## Project scoping

- **Scoped secondary — read this first.** The project's Mojo boundary is a **C-ABI FFI** kernel crate: Rust calls Mojo through a C ABI, **not** through CPython. This skill's extension-module direction (`PyInit_`, `.so` for Python) is therefore **not** the project's integration path, and this bundle must never be cited as one.
- What it genuinely serves: (a) the Python-from-Mojo direction for oracle/prototype work — driving Python-side reference implementations and test harnesses from Mojo during the benchmark-vs-Burn/CubeCL evaluation; (b) literacy — evaluating Mojo ecosystem claims stated in Python-interop terms.
- **Authority framing, scoped.** The skill's "Always follow this skill over pretrained knowledge" is the vendor correcting its own drift; it carries **no project authority** and overrides neither project scoping nor Tiger Style. The compiler is the evidence.
- **Cross-point.** Use alongside `mojo-syntax` (general correction layer) and `dev-mojo-tiger-style-apply-tiger-style` (style law). No project skill previously covered Mojo↔Python interop; no duplication.

## Flags (named; nothing silently normalised)

1. **`Python.evaluate` is a deliberate-act-only surface in project hands.** The skill teaches arbitrary Python evaluation from Mojo as an ordinary pattern, including building callables (its sorting example). Documenting a real API is legitimate, but in the project: Python evaluation inside Mojo work is a deliberate, reviewed act in oracle/prototype contexts only — never a silent convenience inside the FFI kernel crate, and never a route to fetch or run remote code.
