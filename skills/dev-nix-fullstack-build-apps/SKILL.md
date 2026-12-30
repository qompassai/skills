---
name: dev-nix-fullstack-build-apps
description: >-
  Build a complete application as a single Nix flake: packages, dev
  shells, apps, checks, formatter and service modules under the project's
  one pinned nixpkgs revision, composing the flake foundry scaffold, the
  input-bump discipline, and Nix Tiger Style. Use when scaffolding or
  growing a flake that must carry a whole app, adding a layer (package,
  app, dev shell, check, module) to an existing full-stack flake, or
  moving a flake's pinned inputs as a batch act. Trigger keywords: Nix
  flake, full-stack flake, flake.nix, devShell, nix flake check, nixpkgs
  pin, flake.lock.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# Nix full-stack build — a flake that carries a whole app

One job: build a complete application as one Nix flake — packages,
dev shells, runnable apps, and checks in a single pinned,
reproducible artefact — instead of a flake that only wraps a binary
while the rest of the app lives in ad-hoc shell state. This skill is
an adaptation: it composes the foundry scaffold
(`dev-nix-flake-foundry-scaffold`) for the flake's shape and pin, the
input-bump discipline (`dev-nix-flake-bump-inputs`) for moving that
pin, and Tiger Style (`dev-nix-tiger-style-apply-tiger-style`) for
every expression written. It does not rproject them; where they speak,
they govern.

## The full-stack shape

A full-stack flake carries every layer of the app, wired from day
one:

- **Inputs** — `nixpkgs` at the project's single pin (full revision in
  the input URL, per the foundry skill), plus the app's own inputs,
  each deduplicated with `inputs.<name>.inputs.nixpkgs.follows =
  "nixpkgs"` so the app never builds against two nixpkgs revisions.
- **Packages** (`packages`) — the app itself and each deployable
  component as its own derivation, sources filtered deliberately
  (a path interpolated into a derivation is copied into the store;
  filter out VCS data, build output, and anything secret).
- **Dev shells** (`devShells`) — exactly the toolchain the app and
  its battery need: compiler/runtime, test runner, the pin's
  `nixfmt`, `statix`, `deadnix`. Nothing more.
- **Apps** (`apps`) — the entry points a user runs: the server, the
  CLI, the migration tool, each a thin wrapper over a package.
- **Checks** (`checks`) — the app's whole battery as flake checks
  (see `dev-nix-testing-write-tests`), so `nix flake check` is the
  one gate that means "it builds and its tests pass".
- **Formatter** (`formatter`) — the pin's `nixfmt`, declared in every
  flake, so `nix fmt` is the formatter of record.
- **Modules**, when the app is deployed as a service: a NixOS or
  Home Manager module whose options carry description, example,
  type, and merge policy, with secrets supplied at activation time
  by a separately reviewed mechanism — never interpolated into a
  derivation.

Layers inside the app map onto outputs, not directories alone:
entry points are `apps`, domain logic lives in pure functions under
`lib` (testable by evaluation, no derivation needed), data and
packaging are derivations under `packages`. Tests are wired in the
same change that adds the layer they cover, never retrofitted.

## Procedure

1. **Scaffold** with the foundry skill (by hand until the
   flake-foundry MCP server is deployed): pick the kind, render its
   template at the project pin, generate `flake.lock` with
   `nix flake lock`. The lock is committed and never hand-edited.
2. **Grow the outputs layer by layer** — packages, then apps over
   them, then the dev shell, then checks — running the gate after
   each layer so a broken layer is the last thing added.
3. **Write expressions in Tiger Style**: explicit argument sets,
   tagged `{ ok = false; error = ...; }` results for expected
   invalid input, `assert` only for internal invariants, named
   bounds on every fold or traversal, no broad `with`, no floating
   `<nixpkgs>`, functions near or below 70 lines.
4. **Move pins only as a batch act.** An input bump follows
   `dev-nix-flake-bump-inputs`: choose the revision once, bump in
   supplier-outward waves with `nix flake update <name>` (named —
   never a blanket update), read the `flake.lock` diff, and run
   `nix flake check` before the bump counts. Never re-pin locally
   to fix a local problem.
5. **Prove it from a clean state**: `nix flake check` and a build
   of every package from a fresh checkout (or `--rebuild` where the
   claim is reproducibility), so no result depends on state the
   flake does not declare.

## Gate

All bounded, all run in the target dir:

- `nix fmt -- --check flake.nix` — formatter-clean.
- `nix flake check --no-write-lock-file` — evaluates every output
  and runs every check (the app's battery included).
- `nix build .#<package>` for each declared package, and
  `nix run .#<app> -- --help` (or the app's own smoke invocation)
  for each declared app.
- `statix check .` and `deadnix --fail .` — clean under Tiger Style
  review.
- The foundry verify procedure passes: flake parses, lock present,
  lock's nixpkgs rev equals the project pin, formatter declared,
  expected checks declared.

## Pitfalls

- **A wrapper flake, not a full-stack flake** — the binary is a
  package but the dev shell, apps, and checks live elsewhere or
  nowhere. Catch: every layer above is an output of this flake.
- **Two nixpkgs revisions** — an input brings its own nixpkgs and
  the app builds against both. Catch: `follows` on every input;
  `nix flake metadata` shows one nixpkgs rev.
- **Hand-edited or missing lock** — the lock is generated by
  `nix flake lock` / `nix flake update` only, and committed.
- **Secrets in the store** — a secret interpolated into a string
  becomes a world-readable store path. Catch: secrets arrive at
  runtime/activation through a reviewed mechanism, never through
  an expression.
- **Sandbox disabled to make it pass** — never. A build that needs
  `sandbox = false` or network in the build is a design defect to
  fix (fixed-output fetchers with hashes), not a flag to set.

