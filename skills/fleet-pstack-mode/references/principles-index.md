# Principles index — the 24 pstack leaves, cited

The upstream principle leaves are cited, not copied. Source of
record for every entry: hatch
the `principle-*` leaf directories under hatch `~/workspace/cursor-plugins-review-20261217/repo/pstack/skills` (one SKILL.md per leaf),
pstack 0.15.51, MIT, cursor/plugins @ 21fd23b1. Read the leaf in
full before citing the principle; name the choice it changed.

## Core

- principle-laziness-protocol — refactoring, sizing a diff, or tempted to add abstractions. Bias to deletion and the smallest change.
- principle-foundational-thinking — before writing logic: core types, scaffold-vs-feature sequencing, shared state.
- principle-redesign-from-first-principles — integrating a new requirement into an existing design.
- principle-attack-the-premise — two or more fixes sharing one failed premise; test the premise directly.
- principle-subtract-before-you-add — sequencing an addition, refactor, or rewrite; remove dead weight first.
- principle-minimize-reader-load — code that is hard to trace; collapse one-caller wrappers, shrink mutable scope.
- principle-outcome-oriented-execution — planned rewrites and migrations with explicit phase boundaries.
- principle-experience-first — product, UX, or feature-scope tradeoffs; user delight over implementation convenience.
- principle-exhaust-the-design-space — a novel decision with no precedent; build 2–3 competing prototypes.
- principle-build-the-lever — any non-trivial work; build the tool that does or proves it.

## Architecture

- principle-model-the-domain — stateful logic or repeated shape assumptions; encode the domain in a structure.
- principle-boundary-discipline — validation, error handling, framework adapters; guards at boundaries only.
- principle-type-system-discipline — designing types or signatures; make illegal states unrepresentable.
- principle-make-operations-idempotent — commands and loops that run amid crashes and retries.
- principle-migrate-callers-then-delete-legacy-apis — a new internal API while old callers exist; migrate and delete in one wave.
- principle-separate-before-serializing-shared-state — concurrent actors might write the same file, branch, key, or object.

## Verification

- principle-prove-it-works — after a task, before declaring done; verify against the real artefact.
- principle-fix-root-causes — debugging; fix at the first place the system went wrong.
- principle-sequence-verifiable-units — multi-step work; small units, each ending in a check.
- principle-test-behavior-not-implementation — writing or keeping a test; assert observable behaviour.
- principle-explain-the-number — before trusting or acting on a measured number; find what limits it.

## Delegation

- principle-guard-the-context-window — context fills up; route bulk to lanes, keep summaries in the main thread.
- principle-never-block-on-the-human — reversible work; proceed and present the result.

## Meta

- principle-encode-lessons-in-structure — the same instruction written a second time becomes a lint, flag, check, or script.
