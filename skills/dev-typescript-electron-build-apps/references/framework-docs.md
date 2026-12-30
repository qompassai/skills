# Electron — distilled framework docs

Source: Electron documentation (electronjs.org/docs —
introduction, processes, distribution, security) and
electron-builder documentation (electron.build — CLI,
architecture & multi-arch builds).
Version distilled: Electron docs "latest" track and
electron-builder 26 docs track, as consulted 2026-12-30.
A distillation, not a copy; re-distil when the tracks move.

## Build system

- An Electron app is a Node program: the main process runs
  Node with full OS access; each window's renderer runs the
  bundled Chromium. Electron ships its own Chromium and Node
  builds per platform — the app does not use the system's
  browser or Node.
- TypeScript compiles per process (separate tsconfig projects
  for main, preload, renderer). The quick-start template
  builds all three with electron-vite (one
  `electron.vite.config.ts`, output in `out/`), producing the
  files the packaged app loads from inside the asar archive.

## Platform model

- Release binaries exist for exactly three desktop families:
  Windows (x64, arm64), macOS (x64, arm64/universal), Linux
  (x64, arm64). There is no mobile target — no Android, no iOS.
- Cross-building is partial: electron-builder can produce
  Windows NSIS and Linux targets from a Linux host; macOS
  artefacts require a macOS host for signing/notarisation.
  Artefacts for a platform the builder cannot run must be
  executed somewhere before they are called verified.

## Packaging

- electron-builder targets: Windows `nsis` (installer) and
  portable; Linux `AppImage`, `deb`, `rpm`, `tar.*`; macOS
  `dmg`, `zip`. Architecture flags: `--x64`, `--arm64`,
  `--universal` (macOS). electron-builder is this skill's
  packager of record; Electron Forge (the named alternative)
  reaches a different artefact set through its makers
  (Squirrel, dmg, deb, rpm, zip — no AppImage maker), with
  `pnpm package` / `pnpm make` in place of every
  electron-builder command.
- Native Node modules are architecture-specific: rebuild with
  electron-rebuild (or ship prebuilds) for every target arch,
  or the app fails at load on that arch only.

## Signing

- Windows: Authenticode signing with the publisher's
  certificate; unsigned installers trigger SmartScreen warnings
  and are labelled unsigned. macOS: signing + notarisation with
  a Developer ID. Linux: conventionally unsigned.
- Certificates and credentials are distribution-side secrets;
  they are referenced by the packager config/environment, never
  stored in the repo.

## Traps distilled

- Security defaults are the app's responsibility:
  `contextIsolation: true`, `sandbox: true`,
  `nodeIntegration: false`, navigation allow-lists, and a
  minimal contextBridge surface. A preload that exposes raw
  `ipcRenderer` or Node modules defeats the model.
- IPC payloads arrive from a renderer that must be treated as
  untrusted; validate in the main process.
- asar packaging changes path behaviour (`app.asar` vs loose
  files); `__dirname`-relative asset reads that work in dev
  can fail packaged. Files needed as real paths are unpacked
  (`asarUnpack`) deliberately, by name.
- Electron version, Node version and Chromium version move
  together with the Electron release; native modules rebuild
  on every Electron major upgrade.
