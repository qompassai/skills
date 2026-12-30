# Framework docs distilled — Nix / nixpkgs cross-compilation

Source: Nixpkgs manual (cross-compilation chapter and the
stdenv dependencies section) and the official NixOS Wiki
"Cross Compiling" article; nixpkgs `androidenv` docs.
Version distilled: nixpkgs unstable manual / wiki as consulted
2026-12-30 (nixpkgs is a rolling tree; the flake.lock pin in
each app repo is the version of record for that app).
Distilled: 2026-12-30. Work from this file with the network down.

## Build system

- A flake exposes `packages.<system>.<name>`, `devShells`,
  `checks` and apps; `flake.lock` pins every input to an exact
  revision. `nix build`, `nix develop` and `nix flake check`
  are the working verbs.
- A package is a derivation, normally written for
  `callPackage`: dependencies are declared, the builder runs
  in a sandbox, and the output lands in the (world-readable)
  Nix store.

## Platform model

- Every build distinguishes buildPlatform (runs the build),
  hostPlatform (runs the result) and targetPlatform. Two entry
  points configure cross: `pkgs.pkgsCross.<example>` with
  preconfigured systems (e.g. `aarch64-multiplatform`,
  `mingwW64`, `raspberryPi`), or an explicit nixpkgs import
  with `localSystem` and `crossSystem` (examples in
  `lib/systems/examples.nix`).
- In a cross dev shell the compiler tools are prefixed
  (`aarch64-unknown-linux-gnu-gcc`); `$CC`, `$LD` and friends
  point at the prefixed tools. Writing a derivation is
  preferred over shell hacking once cross is the goal.
- Dependency classes decide correctness: tools that run during
  the build go in `nativeBuildInputs`; libraries and data for
  the result go in `buildInputs` (the manual's depsBuild*/
  depsHost* tables are the full form).

## Packaging

- Outputs are store paths; `nix copy` ships a closure to
  another machine or a binary cache. Bundling an installer
  (Windows) or an app bundle is a downstream step outside Nix.
- Android: `androidenv` composes Android SDK platforms,
  build-tools, NDK and related components into an environment
  (used via `mkShell`); it supplies tools to a build, it does
  not assemble APKs. Composition requires the package set to
  be imported with `config.android_sdk.accept_license = true`
  (plus `config.allowUnfree = true`, the SDK being unfree);
  `legacyPackages` carries the default unaccepted config, so
  an Android shell needs its own configured import.

## Signing

- Nix signs nothing here. Store paths are world-readable, so
  no secret (keystore, token) may be a derivation input.
  Signing happens in the framework's own step, with keys
  supplied at build time from outside the store.

## Traps

- Exec format error at build time: a dependency landed in the
  wrong input class for a cross build.
- Some packages simply do not cross-compile (their build runs
  target binaries); per-package evidence decides, and a native
  or remote builder is the fallback.
- Unlocked or drifting inputs silently change the toolchain.
- Piecewise extension of a computed attrset: binding
  `packages = forAll (…)` and then adding
  `packages.<system>.<name> = …` fails with "attribute
  'packages' already defined" — piecewise paths merge only
  over attrset literals. Bind once, merging computed sets
  with `lib.recursiveUpdate`.
