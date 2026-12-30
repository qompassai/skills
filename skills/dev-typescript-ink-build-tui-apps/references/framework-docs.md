# Ink — distilled framework docs

Source: Ink project documentation — the README of
github.com/vadimdemedes/ink (components, hooks, API, testing).
Version distilled: Ink 8.0.0 — the npm `ink@8.0.0` package
(engines: Node >=22; peers: react >=19.3, @types/react
>=19.3) with ink-testing-library 4.0.0, README of record
(repository master at bf22b00) as consulted 2026-12-30.
A distillation, not a copy; re-distil when it moves.

## Build system

- Ink is a library, not a toolchain: a TypeScript/React app
  compiled with the project's own tsc/bundler to plain Node
  JavaScript. The entry file calls `render(<App />)` and is
  the package's `bin`.
- Rendering is React reconciled to terminal text: Yoga
  computes the flexbox layout, Ink writes frames to stdout,
  re-rendering on state change. `render` options include
  custom stdout/stdin/stderr streams, `exitOnCtrlC`,
  `patchConsole`, incremental rendering and an alternate
  screen mode.

## Platform model

- The platform is "a terminal": any OS with Node and a TTY —
  Windows (Windows Terminal, PowerShell, conhost), Linux
  x86_64 and aarch64 equally, since the artefact is
  architecture-independent JavaScript plus the user's Node.
- interactivity needs raw mode on stdin (`useStdin` exposes
  `isRawModeSupported` and `setRawMode`); where raw mode is
  unavailable (pipes, some CI), the app must degrade to
  non-interactive output or refuse cleanly.
- There is no mobile platform: a phone terminal emulator is a
  terminal the user brings, not a target Ink ships to.

## Packaging

- npm package with a `bin` entry and a shebang on the entry
  file is the native distribution form.
- Single-file executables are a packaging layer on top:
  Node SEA, in exact steps — bundle to one self-contained
  ESM file (tsup via `tsup.config.ts`: `noExternal` covers
  every dependency; Ink 8's top-level await rules out a
  CommonJS bundle, and tsup 9 takes neither `--outfile`
  nor a CLI `--no-external`), embed that bundle in
  `sea-config.json` as an asset behind a small CommonJS
  launcher main (SEA main scripts always run as CommonJS;
  the launcher writes the asset to a temp `.mjs` file and
  imports it), generate the blob with
  `node --experimental-sea-config`, copy the target's Node
  binary, inject with postject under the sentinel fuse
  `NODE_SEA_FUSE_fce680ab2cc467b6e072b8b5df1996b2`.
  The artefacts are per-OS/per-architecture: win-x64,
  linux-x64, linux-arm64 are built separately, each on its
  own architecture.
- The `create-ink-app` scaffolder (3.0.2) is stale against
  this release line: it pins ink ^4.1.0 / react ^18 in both
  its JavaScript and `--typescript` forms and lays out
  `source/` — new projects are scaffolded by hand (see the
  skill).

## Signing

- npm publishing uses the publisher's npm identity. Standalone
  Windows executables follow the project's user-side signing
  rule; unsigned ones are labelled unsigned. No other signing
  regime applies — there is no store artefact.

## Traps distilled

- `<Static>` output is permanent and excluded from later
  renders; anything that must update belongs outside it, and
  mixing the two wrongly duplicates or freezes output.
- Every render writes a frame: unbounded lists and per-frame
  full re-renders are the performance failure mode; window to
  `useWindowSize` and keep per-frame work bounded.
- Input arrives through `useInput` as (input, key) pairs —
  paste, escape sequences and control keys arrive as data,
  not as single keystrokes; handlers must bound and sanitise.
- Focus (`useFocus`/`useFocusManager`) is manual state;
  multiple active inputs without a focus model eat each
  other's keystrokes.
- Testing is a first-class route: ink-testing-library renders
  to a fake terminal and asserts on frames and stdin writes —
  the substitute for a TTY in CI, not for one real-terminal
  run before release.
