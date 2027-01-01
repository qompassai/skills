---
name: dev-rust-rust-analyzer-navigate-code
description: >-
  Navigate and refactor Rust codebases through the language server
  instead of text search: go-to-definition, find-references, hover
  types, go-to-implementation for trait impls, call hierarchy in both
  directions, and document/workspace symbol inventories — all through
  the project's theodolite LSP bridge (the bacon-ls route), never a
  bare rust-analyzer assumption. Includes the refactor protocol:
  LSP impact analysis and a dry-run report before any rename, move,
  extract, or inline, then a full build+test gate after. Use when
  exploring an unfamiliar Rust crate, tracing who calls what, finding
  every implementor of a trait, mapping a project's symbol structure,
  or planning a safe refactoring. Trigger keywords: LSP, go to
  definition, find references, call graph, call hierarchy, trait
  implementations, symbols, navigate, rename symbol, refactor,
  theodolite.
compatibility: >-
  Requires cargo/rustc on Linux with the project theodolite LSP bridge (the bacon-ls route) serving rust-analyzer; a bare rust-analyzer assumption is not the route, and refactors land only behind the dry-run impact report and the build+test gate.
metadata:
  domain: software-development
  language: rust
---

# Rust LSP Navigation & Safe Refactoring — the theodolite route

One job: questions about Rust code structure — where is this
defined, who uses it, who implements this trait, what calls this,
what is in this crate — are answered by the language server, which
knows the types, not by grep, which knows the spelling. And no
refactoring lands on a guess: the LSP impact report comes first,
the edit second, the gate last.

Clean-room synthesis (concepts only, all wording original) of five
single-operation skills surveyed in actionbook/rust-skills —
`rust-code-navigator`, `rust-trait-explorer`, `rust-call-graph`,
`rust-symbol-analyzer`, `rust-refactor-helper`. That repository has
no LICENSE file , so nothing was copied; see
PROVENANCE.md.

## The route 

- Project Rust diagnostics and LSP work run through **theodolite**,
  the unified LSP bridge, over the bacon-ls route — the three
  operating facts in dev-rust-tiger-style-apply-tiger-style §"Rust diagnostics
  route" apply (bacon backend opt-in, locations file must exist and
  be fresh at session start, producer before consumer). A pass that
  cannot satisfy the session-start check says so and falls back to
  `cargo` + ripgrep with the limitation named — it does not silently
  trust stale diagnostics.
- Editor-side, the same operations are Neovim's built-in LSP client
  against the project's pinned toolchain (diver-lsp-regenerate-configs
  governs config generation).

## The operations

| Question | LSP operation | Notes |
|---|---|---|
| Where is this defined? | `textDocument/definition` (+ `declaration` where they differ) | Follow to the definition, not the re-export |
| Who uses this? | `textDocument/references` | Include declarations once, then read the call sites by category (prod / test / macro) |
| What type is this, here? | `textDocument/hover` | Settles inference questions grep cannot |
| Who implements this trait? / What does this type implement? | `textDocument/implementation` | The trait-explorer question; check blanket impls separately — they hide |
| Who calls this? What does it call? | `callHierarchy/incomingCalls` / `outgoingCalls` | State depth and direction up front; a call graph without a depth bound is a phone book |
| What is in this file / crate? | `textDocument/documentSymbol`, `workspace/symbol` | Filter by kind (struct, trait, fn, mod) for a structure map; visibility and derives come from the definition, not the symbol list |
| Is it safe to change this? | references + call hierarchy + hover on the public surface | Feeds the refactor protocol below |

## The refactor protocol

For rename, move-to-module, extract-function, inline — any change
whose blast radius is the question:

1. **Impact analysis (LSP, before touching a file):** definition
   location; every reference, grouped by file and kind; callers via
   call hierarchy; trait impls affected; public-API surface touched
   (a `pub` rename is a breaking change — say so in the report).
2. **Dry-run report:** the change list the refactor will make,
   file by file, plus the named risks (doc links, stringly-typed
   references the LSP cannot see — config files, SQL, FFI names,
   serialized field names). Ripgrep sweeps for those blind spots
   are part of the protocol, not a substitute for step 1.
3. **Execute** with the editor/LSP rename where the tool supports
   it (it updates what the compiler sees); hand-edit only the blind
   spots from step 2.
4. **Gate:** `cargo build --locked` + `cargo test --locked`, clippy
   per dev-rust-tiger-style-apply-tiger-style, and a re-run of find-references on
   the old name — zero hits outside history/changelog text, or the
   leftovers are named.

## Pitfalls / failure catalogue

- **Grep-driven rename** — misses renamed re-exports, macro-generated
  uses, and trait-method call sites; finds string false positives.
  Catch: LSP first (§Operations), grep only for the blind spots.
- **Stale diagnostics trusted** — the bacon locations file predates
  the session, so "no errors" describes yesterday's tree. Catch:
  the session-start freshness check in dev-rust-tiger-style-apply-tiger-style.
- **Unbounded call hierarchy** — depth-∞ traversal of a hub function
  (`new`, `clone`, an error constructor) returns noise. Catch:
  state depth (default 3) and direction before running it.
- **Blanket impls missed** — go-to-implementation lists direct
  impls; a `impl<T: Bound> Trait for T` is found by reading the
  trait's own module. Catch: the trait-explorer step checks the
  trait definition site for blanket impls explicitly.
- **Refactor without the dry run** — the first compile error becomes
  the impact analysis, at ten times the price. Catch: protocol
  step 2 is a written report, not a feeling.

## Gate list

- Navigation answers cite the operation and the file:line they
  landed on — a structural claim without an LSP landing point is
  unverified.
- Refactors: impact report filed with the change; post-gate
  `cargo build --locked` + `cargo test --locked` green; old-name
  reference sweep at zero or named.
- Discoverability: `muse.skill_search` for "LSP navigate rust"
  returns `dev-rust-rust-analyzer-navigate-code`.

## Outputs

- Artefact: the LSP answer (definition, references, implementations, call hierarchy or symbol inventory) from the theodolite bridge, and for a refactor the dry-run impact report before the edit, landed in the project tree the procedure names.
- Verification: the post-refactor cargo build --locked and cargo test --locked output; an edit landed without the impact report first, or without the gate output after, is not done.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.
