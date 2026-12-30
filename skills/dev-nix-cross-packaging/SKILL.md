---
name: dev-nix-cross-packaging
description: >-
  Use Nix flakes as the cross-compilation and packaging support layer for project apps: pinned toolchains, pkgsCross cross systems for Linux aarch64 and mingwW64 Windows targets, nativeBuildInputs versus buildInputs discipline, flake packages and checks, and an androidenv-supplied Android SDK and NDK shell in which the framework build runs. States the limits plainly: Nix supplies the Android environment, not the APK, and cross support is per-package. Use when packaging an app with Nix or cross-building it for aarch64. Trigger keywords: Nix flake, pkgsCross, cross compile aarch64, nix build, androidenv, packaging.
license: MIT
metadata:
  origin_lane: framework-app-skills-20261230
---


# Nix — the cross-compilation and packaging support layer

One job: reproducible builds and packages for the other
framework skills' artefacts, using flakes — pinned toolchains,
cross systems through `pkgsCross`, per-platform dev shells and
packages, and the Android SDK/NDK environment where nixpkgs
genuinely provides it. Nix is not an app language and this
skill builds no app by itself; it is the support layer the
framework rows name. It composes `dev-nix-fullstack-build-apps`,
`dev-nix-flake-foundry-scaffold` and
`dev-nix-tiger-style-apply-tiger-style`.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes, as a cross target with limits | Cross-built binaries via `pkgsCross.mingwW64` for packages that support it; installers are not a Nix product | Cross route exists per-package, not universally — many packages do not cross-build; the framework's own Windows build stays the route of record where Nix cross fails |
| Linux x86_64 | Yes | Flake `packages.x86_64-linux.*`: binaries, bundles, closures copyable to another machine (`nix copy`) | Primary platform |
| Linux aarch64 | Yes | `packages.aarch64-linux.*`, cross-built from x86_64 via `pkgsCross.aarch64-multiplatform` or built natively / via a remote aarch64 builder | Cross works where the package's dependency tree cross-builds; test failures in cross are common and are reported, not hidden |
| Android | Partial — support only | A pinned Android SDK/NDK environment (`androidenv`) inside a dev shell, in which the framework's own Gradle/NDK build runs | Nix supplies the environment, not the APK: signing and APK/AAB assembly stay with the framework route (Godot, love-android, Qt). There is no general nixpkgs "build my APK" function and this skill does not invent one |

## Scaffold

A flake at the app repo root (the app itself belongs to its
framework skill; this layer wraps it):

```text
myapp/
  flake.nix         -- inputs pinned in flake.lock
  flake.lock
  nix/package.nix   -- callPackage-style derivation for the app
  <the app tree, per its framework skill>
```

```nix
{
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";
  outputs = { self, nixpkgs }:
    let
      forAll = nixpkgs.lib.genAttrs [ "x86_64-linux" "aarch64-linux" ];
      # The Android SDK is unfree and licence-gated, so the package
      # set the Android shell is composed from must be an explicit
      # import carrying that config (see the Android section);
      # nixpkgs.legacyPackages carries the default, unaccepted
      # config and cannot be reconfigured after the fact.
      androidPkgsFor = system: import nixpkgs {
        inherit system;
        config = {
          allowUnfree = true;
          android_sdk.accept_license = true;
        };
      };
      nativePackages = forAll (system:
        let pkgs = nixpkgs.legacyPackages.${system}; in {
          default = pkgs.callPackage ./nix/package.nix { };
        });
      crossPackages = {
        x86_64-linux = {
          cross-aarch64 =
            nixpkgs.legacyPackages.x86_64-linux.pkgsCross.aarch64-multiplatform.callPackage ./nix/package.nix { };
        };
      };
    in {
      # `packages` is bound exactly once. Do NOT bind it to
      # `forAll (…)` and then extend it piecewise with a
      # `packages.<system>.cross-aarch64 = …` line: Nix merges
      # piecewise attribute paths only over an attrset literal,
      # and a `forAll (…)` application is not one, so that form
      # fails with "attribute 'packages' already defined". Merge
      # the two attrsets explicitly with lib.recursiveUpdate
      # (a deep merge) instead, as here.
      packages = nixpkgs.lib.recursiveUpdate nativePackages crossPackages;
      devShells = forAll (system:
        let
          pkgs = nixpkgs.legacyPackages.${system};
          androidSdk = (androidPkgsFor system).androidenv.composeAndroidPackages {
            platformVersions = [ "34" ];       # the platform the app needs
            buildToolsVersions = [ "34.0.0" ]; # matching build-tools
            includeNDK = true;
          };
        in {
          default = pkgs.mkShell { packages = [ ]; };
          android = pkgs.mkShell {
            packages = [ androidSdk.androidsdk ];
            shellHook = ''
              export ANDROID_HOME="${androidSdk.androidsdk}/libexec/android-sdk"
              export ANDROID_SDK_ROOT="$ANDROID_HOME"
            '';
          };
        });
    };
}
```

## Build, run, test loop

- Develop: `nix develop` (the shell carries exactly the
  pinned toolchain), then the framework skill's own loop.
- Build: `nix build .#default`; check: `nix flake check`.
- Tests run inside the package derivation (`doCheck = true`)
  or as flake checks, from day one, half validation and half
  adversarial at the app level (the framework skill owns the
  split; this layer's job is that the tests actually run in
  the build, not only on a developer machine). A derivation
  with `doCheck = false` to make the build pass is a defect,
  reported as such.

## Cross-compilation per platform

**Linux aarch64 from x86_64.** Use `pkgsCross.aarch64-multiplatform`
(preconfigured `crossSystem`) or an explicit
`{ localSystem = "x86_64-linux"; crossSystem = "aarch64-linux"; }`
nixpkgs import. In derivations, build-time tools belong in
`nativeBuildInputs` (they run on the build machine) and
libraries in `buildInputs` (they are for the host/target) —
mixing them is the classic cross failure ("cannot execute
binary file: Exec format error" means a build-machine binary
was built for the target, or the reverse). Prefer writing a
derivation over hacking in a cross dev shell: in a shell, cross
tools are prefixed (`aarch64-unknown-linux-gnu-gcc`, `$CC`,
`$LD`), and plain `gcc` is the native one. Where the tree
supports it, a native aarch64 builder (remote builds) or
binfmt emulation is the fallback, named as slower and weaker
evidence than a real cross build plus an aarch64 run.

**Windows.** `pkgsCross.mingwW64` cross-builds some packages
from Linux. Treat success as per-package evidence: try it,
report the result, and where it fails keep the framework's
native Windows build as the route. Nix on Windows itself is
not a supported host route for this layer.

**Android.** Compose the environment with nixpkgs'
`androidenv` (SDK platforms, build-tools, NDK) inside
`mkShell`, export `ANDROID_HOME` / `ANDROID_SDK_ROOT` from the
shell, then run the framework's own build (Gradle tasks, Godot
export) inside it. Licence acceptance is mandatory and comes
first: `composeAndroidPackages` refuses to compose unless the
nixpkgs package set it is called on was imported with
`config.android_sdk.accept_license = true`, and because the
SDK is unfree that import also needs
`config.allowUnfree = true`. That config cannot be set on
`nixpkgs.legacyPackages` — it carries the default, unaccepted
config — so the Android shell uses its own
`import nixpkgs { inherit system; config = { allowUnfree =
true; android_sdk.accept_license = true; }; }`, exactly as the
scaffold's `androidPkgsFor` does. Without it the Android leg
fails at first evaluation with the licence refusal. That is the genuine extent of nixpkgs
Android support for app authors: a reproducible SDK/NDK
supply. Signing keys never enter the Nix store — the store is
world-readable; keys come from the project secret store at
build time, outside the derivation.

## Project defaults

Tiger Style through `dev-nix-tiger-style-apply-tiger-style`:
explicit systems lists, no `with` soup, pinned inputs, every
derivation's bounds named. Ponytail: one flake per app, no
framework-of-frameworks, no overlay unless a patch is the
point. Project rule: no flake lives inside a skill directory —
flakes live in app repos. Inputs are locked in `flake.lock`
and bumped deliberately (`dev-nix-flake-bump-inputs`).

## Gate

Bounded, on the host:

```sh
nix flake check
nix build .#default
nix build .#cross-aarch64 --print-out-paths
file $(nix build .#cross-aarch64 --print-out-paths)/bin/*
```

The `file` check is the honesty gate for cross claims: the
artefact's architecture is read from the artefact, not from
the attribute name. A cross build that was never run on its
target is reported cross-built-but-unrun.

## Pitfalls

- **nativeBuildInputs / buildInputs swapped** — the exec-format
  error above. Catch: derivation review against the cross docs.
- **Secrets in the store** — anything a derivation reads is
  copied into a world-readable store path. Catch: keys and
  tokens are runtime inputs, never derivation inputs.
- **Unpinned inputs** — a flake without a lock, or a lock
  bumped silently, is a different toolchain each build. Catch:
  `flake.lock` committed, bumps are their own change.
- **doCheck off** — the build "passes" because tests were
  skipped. Catch: gate reads the derivation; skipped checks are
  reported as untested.
- **Claiming Nix built the APK** — it supplied the SDK. Catch:
  the Android cell's honesty label, in every report.
