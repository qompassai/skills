---
name: dev-typescript-electron-build-apps
description: >-
  Build a desktop application with Electron and TypeScript:
  a hardened main process, a sandboxed preload bridge over IPC,
  a renderer with no Node access, vitest and Playwright-Electron
  tests from day one, and packaged releases for Windows and for
  Linux x86_64 and Linux aarch64 through electron-builder (the
  packager of record; Electron Forge is the named alternative),
  with native modules rebuilt per target
  architecture. Electron has no Android target. Use when
  scaffolding, extending, securing, or packaging an Electron
  desktop app. Trigger keywords: Electron, desktop app, main
  process, preload, IPC, electron-builder, Electron Forge,
  NSIS, AppImage, deb, aarch64 packaging.
license: MIT
compatibility: Requires Node and pnpm with electron-builder as the packager of record (Electron Forge is the named alternative), a Windows or Linux build host per target, and Playwright-Electron for the smoke gate; Electron has no Android target.
metadata:
  origin_lane: framework-app-skills-20261230
---

# Electron — a desktop app with bundled Chromium

One job: a desktop application in TypeScript whose UI is a web
renderer inside Chromium that Electron bundles, with privileged
work in a Node main process and a narrow preload bridge between
them. The bundle is the trade: the app carries its own Chromium
and Node, so it behaves the same on every supported desktop —
and the artefact is large. This skill composes
`dev-typescript-tiger-style-apply-tiger-style`,
`dev-typescript-testing-write-tests`, and, when the renderer is
a full web frontend, `dev-typescript-fullstack-build-apps`.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes | NSIS installer or portable exe (x64; arm64 where the packager target is set) | Bundled Chromium + Node — not a native-UI app |
| Linux x86_64 | Yes | AppImage, deb, rpm, or tarball (x64) | Bundled Chromium + Node |
| Linux aarch64 | Yes | AppImage, deb, or tarball built with `--arm64` | Bundled Chromium + Node; native modules must be rebuilt for arm64 |
| Android | No | None | Not a target: Electron ships binaries only for Windows, macOS and Linux. For a phone app use `dev-typescript-react-native-build-apps` (native) or, knowingly, `dev-typescript-capacitor-build-apps` (WebView wrapper) |

## Scaffold

The packager of record is **electron-builder**, end to end:
the scaffold below is an electron-builder project, and the
packaging commands, the gate, `references/framework-docs.md`
and the framework spec are all electron-builder. Electron
Forge is the named alternative at the end of this section —
one packager per project, never both.

pnpm is not assumed to be on PATH. Bootstrap it once per
machine, pinned, before any step below:

```bash
npm install -g pnpm@10.34.10
# if the npm global prefix is not on PATH, install into the
# user prefix instead and put ~/.local/bin on PATH:
#   npm install -g --prefix ~/.local pnpm@10.34.10
# or, where the Node install ships Corepack:
#   corepack enable && corepack prepare pnpm@10.34.10 --activate
pnpm --version   # must print 10.34.10 before continuing
```

The project then pins that same version in the
`packageManager` field of `package.json`.

```bash
yes '' | pnpm create @quick-start/electron@latest <app-name> --template react-ts
cd <app-name>
pnpm install
```

Why this exact form (verified against the current
create-electron / electron-vite docs and a live run,
2026-12-30): under pnpm the template flag is passed directly
— the npm-style `-- --template react-ts` is ignored by pnpm
and the scaffolder drops into the interactive "Select a
framework" prompt. `--template react-ts` answers the
framework and TypeScript prompts; two yes/no prompts remain
(add the Electron updater plugin? enable the download mirror
proxy?), both defaulting to No. The `yes ''` pipe accepts
both defaults, making the command fully non-interactive;
run it interactively instead and the same defaults apply.
The template ships `electron-builder.yml`, an
`electron.vite.config.ts`, and the layout below — it IS the
electron-builder route, not a Forge project.

Pin Node in `.nvmrc` and `packageManager` in `package.json`;
one pnpm lockfile. Layout:

- `src/main/` — main process: app lifecycle, windows, IPC
  handlers, filesystem and OS access. All privilege lives here.
- `src/preload/` — the bridge: exposes a small, typed,
  allow-listed API via `contextBridge`. Nothing else crosses.
- `src/renderer/` — the UI: no Node integration, no `remote`,
  `contextIsolation: true`, `sandbox: true` on every window.
- `src/shared/` — IPC channel names and payload types shared by
  all three processes; payloads validated at the main-process
  boundary with a runtime schema.
- `electron-builder.yml` — packaging config, checked in,
  per-platform targets named explicitly.
- `electron.vite.config.ts` — one Vite config building main,
  preload and renderer into `out/`; the packaged app loads
  files from `out/`, never a dev server.

## Build, run, test loop

- Develop: `pnpm dev` (electron-vite: dev server + Electron);
  `pnpm start` previews the production build. The renderer
  dev server is a dev convenience only — the packaged app
  loads files, and the gate tests that form.
- Test tooling: the template ships no test runner. Install
  before gating on tests:

  ```bash
  pnpm add -D vitest @playwright/test
  ```
- Test: `pnpm exec tsc --noEmit` for all three tsconfig
  projects, vitest for main-process and domain logic, and
  Playwright's Electron support for end-to-end runs against the
  built app. Tests land with each feature, half validation
  (window opens, IPC round-trip, file saved) and half
  adversarial (malformed IPC payload, oversized file, renderer
  attempting a blocked navigation or a Node call it must not
  have).
- Every IPC handler validates its payload as untrusted input:
  the renderer is treated as hostile by design.

## Cross-compilation per platform

- **Toolchain:** Node pinned; the packager downloads the
  matching Electron binary per OS/architecture. Native
  (`.node`) modules are rebuilt per target with
  `electron-rebuild` or prebuilds — an x64 native module in an
  arm64 package is the classic silent failure.
- **Windows:** `pnpm exec electron-builder --win --x64`
  (NSIS target). Building Windows artefacts from a Linux host works
  for electron-builder's NSIS target; test the installer on a
  Windows machine before calling it a release.
- **Linux x86_64:** `pnpm exec electron-builder --linux --x64`
  with targets `AppImage,deb` (add `rpm` where the audience
  needs it).
- **Linux aarch64:** `pnpm exec electron-builder --linux
  --arm64` with the same targets; run the result on real arm64
  hardware or an arm64 VM — an artefact that was never executed
  is unverified, and this is where native-module rebuilds bite.
- **Signing:** Windows code signing and macOS notarisation are
  user-side distribution acts (certificates live in the project
  secret store, never in the repo); an unsigned Windows build is
  labelled as such, never passed off as a signed release.
  Linux artefacts are conventionally unsigned; Android signing
  does not exist here because Android is not a target.
- **Traps:** building all platforms from one host and shipping
  untested artefacts; `asar` packing hiding a path bug that dev
  mode's loose files masked; auto-update configured against a
  feed that does not exist; deep links and single-instance
  handling differing per OS.

## Named alternative — Electron Forge

A project that chooses Forge uses Forge end-to-end instead;
nothing above mixes. Its scaffold (create-electron-app 8.x —
the old `webpack-typescript` template no longer exists; the
error text itself names the current form):

```bash
pnpm create electron-app@latest <app-name> --template webpack --typescript
```

The Forge scaffolder installs with npm internally: delete
the `package-lock.json` it leaves and run `pnpm install` to
restore the one-pnpm-lockfile rule. Its layout is a flat
`src/` (`main.ts` / `preload.ts` / `renderer.ts`) with
`forge.config.*` and webpack configs at the root — not the
layout above. Packaging is `pnpm package` / `pnpm make` with
Forge makers (zip, deb, rpm, Squirrel; there is no AppImage
maker, and no `electron-builder` command exists in a Forge
project). The Forge gate is the same shape rprojectd: `tsc`
clean, `pnpm exec vitest run` green (same install step),
`pnpm make` produces a maker artefact that launches.

## Project defaults

Tiger Style: explicit contracts at the IPC boundary, named
`*_MAX` bounds on payloads, files, and window counts, typed
errors across the bridge. Ponytail: one packager, the smallest
preload surface that works, no speculative main-process
services. Tests from day one in the project split. Toolchain
pinned (`.nvmrc`, lockfile); a Nix pin, where the project uses
one, lives in the app repo, never inside this skill.

## Dynamic tool loading

Default surface: shell, editor, `tsc`, vitest. Playwright's
Electron driver loads only for end-to-end work; packaging tools
load only when a release target is being built.

## Gate

- `pnpm install --frozen-lockfile` succeeds.
- `pnpm exec tsc --noEmit` clean across main, preload, renderer.
- `pnpm exec vitest run` green; the Playwright-Electron smoke
  path launches the built app and passes.
- The host platform's package builds (`--linux --x64` on a Linux
  host) and the packaged binary launches; other targets are
  reported as built-but-unrun unless they were executed.

## Pitfalls

- **Renderer with Node access** — `nodeIntegration: true` or a
  fat preload turns any XSS into local code execution. Catch:
  sandboxed renderer, allow-listed bridge, payload validation
  in main.
- **Claiming an Android build** — there is none. Catch: the
  platform table; route phone work to React Native or, with
  its label, Capacitor.
- **Wrong-architecture native modules** — Catch: rebuild per
  target and execute the arm64 artefact before reporting it.
- **Dev-server success as release proof** — Catch: gate on the
  packaged app loading local files.
- **Two packagers** — Forge and electron-builder configs
  drifting apart. Catch: one packager of record per project.
## Outputs

- Artefact: the Electron app in the project's own tree — main, preload, renderer and shared IPC types — and the packaged release per target from the one packager of record.
- Verification: `tsc --noEmit` across main, preload and renderer, the vitest run, the Playwright-Electron smoke run against the packaged app, and a launch of the packaged binary per target claimed.
- Failure output: the failing gate's log excerpt and the named pitfall it matches, reported before any retry; a target not executed is reported as built-but-unrun.
