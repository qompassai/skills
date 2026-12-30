# Project intake notes — mojo-syntax

Project-authored file. It is NOT part of the upstream skill; the upstream files in this bundle (SKILL.md, references/idiomatic-mojo.md) are copied verbatim and are never edited by the project. These notes record provenance, the staged-vs-mirror delta found at build time, assessment, and flags.

## Provenance

- Upstream repository: github.com/modular/skills (Modular).
- Upstream path: `mojo-syntax/` (SKILL.md + `references/idiomatic-mojo.md`).
- Version intaken: repo HEAD `67c90131e0fecec54add19e7a1952d37509c6bf9`.
- Licence: **Apache License 2.0 with LLVM Exceptions** (repo-root LICENSE). A copy is banked in this bundle as `LICENSE`.
- Intake: skills.sh batch 7, user commission 2026-12-19 19:05 PT; staging by the main agent's own hand under the user approval of 2026-12-19 19:11 PT (hatch `~/workspace/skill-batch7-20261219/` — FETCH-mojo-syntax.md, REVIEW-mojo-syntax.md, BATCH7-RECORD.md).
- Payload check (at evaluation): prose + Mojo code fences only; no scripts bundled; no obfuscation shape. Nothing was executed, imported, or installed at intake or build.

## Delta report — staged text vs the read-of-record mirror (build gate)

The evaluation read this skill in full via the MDSkill full-text mirror. The staged SKILL.md at the pin above was diffed against that read-of-record text at build time (2026-12-19). **A delta was found: the staged revision is newer than the mirror snapshot the REVIEW was written against.** The build was stopped for a full re-read of the staged text, which was performed before registering; the project notes below describe the staged text, not the mirror snapshot. Material deltas:

- `borrowed` → **`imm`** (mirror snapshot: `read`); `read` is itself listed as a deprecated synonym the compiler warns on.
- `fn` is a **hard parse error — removed, no valid use remains** (mirror snapshot: "deprecated and being removed"). The mirror-era internal tension (a nested `@parameter fn` exception) is gone: the staged text's closure section uses unified closures and capture lists.
- Lifecycle: `__deinit__(deinit self)` replaces `__del__`; move constructor is `__init__(out self, *, deinit move: Self)` (mirror: `deinit take`).
- Pointers: `UnsafePointer` and the legacy aliases are **removed**; the staged text teaches `Pointer[T, O]`, `MutPointer` / `ImmPointer`, `alloc(Layout[T](length=n))` returning an `Allocation`, and `List`-first heap buffers — none of this was in the mirror snapshot.
- Origins: the staged text teaches the post-rename origin set (`MutUntrackedOrigin`, `ImmUntrackedOrigin`, `ImmStaticOrigin`) and a hard rule — **never write `AnyOrigin`/`UnsafeAnyOrigin` in any spelling** unless an API's function type demands it (mirror snapshot taught `MutAnyOrigin`/`MutExternalOrigin`).
- Pattern matching: `match` / `comptime match` / `if case` / `while case` are **stabilized** in the staged text (mirror snapshot: "No `match` statement").
- Testing: the `mojo test` CLI subcommand was removed; test files run via `mojo run` against a `TestSuite.discover_tests` runner.
- A review gate is added up front: compiling is not the bar for review — diffs are checked against `references/idiomatic-mojo.md` and the Mojo style guide.
- Smaller deltas: `var` is required for every new declaration (a section of its own); `InlinedFixedVector` → `Array` (mirror: `InlineArray`); `s[byte=i]` returns `StringSpan` (mirror: `StringSlice`); `len(s)` deprecated in favour of `s.byte_length()` / `s.count_codepoints()`.

Consequence: several drift caveats in REVIEW-mojo-syntax.md were written against the older mirror snapshot and are **cured at this pin**. The standing risk is unchanged in kind: upstream revises this file faster than any static intake, and the skill-improvement loop's update leg owns re-pins.

## Project scoping

- **Bounded role.** Project Mojo posture (Loaph framework research, 2026-12-19): no framework integration — Mojo serves as a C-ABI FFI kernel crate only, benchmarked vs Burn/CubeCL. This skill is knowledge for exactly that surface: writing and reviewing the kernel crate's Mojo.
- **Authority framing, scoped.** The skill's "Always follow this skill over pretrained knowledge" is the vendor correcting its own language's drift — recorded the azure-diagnostics way: it carries **no project authority**. It does not override project scoping, Tiger Style, or any user ruling. Where the skill and a compile check disagree, **the compiler is the evidence**.
- **Build-to-verify demand.** The skill's "always attempt to test generated Mojo by building projects" binds when a Mojo toolchain is in play. The project has no Mojo toolchain commissioned at intake; no gate was run under this bundle, and none is claimed.
- **Cross-point.** Style law for Mojo lives in the project skill `dev-mojo-tiger-style-apply-tiger-style` (SK registry: that skill). This bundle is the language/API correction layer; that skill is the style standard. They are complementary, not duplicates: where both apply, both are read — syntax from here, style and safety contracts from there.
