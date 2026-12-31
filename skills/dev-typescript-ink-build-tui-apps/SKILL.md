---
name: dev-typescript-ink-build-tui-apps
description: >-
  Build an interactive terminal application with Ink and
  TypeScript: React components rendered to the terminal with a
  flexbox layout, hooks for input, focus and window size, state
  kept in a framework-free core, ink-testing-library and vitest
  tests from day one, and distribution as an npm package or a
  single-file executable for Windows and for Linux x86_64 and
  Linux aarch64 terminals. Ink is a terminal UI; Android is
  reachable only inside a terminal emulator and is not an app
  target. Use when scaffolding, extending, testing, or
  distributing an Ink TUI or CLI. Trigger keywords: Ink, TUI,
  terminal UI, CLI, React for CLI, useInput, useFocus,
  ink-testing-library, terminal app.
license: MIT
compatibility: Requires Node and pnpm, TypeScript, vitest with ink-testing-library, and a real terminal (TTY) for the terminal proof; executables are built per target architecture (Windows, Linux x86_64, Linux aarch64).
metadata:
  origin_lane: framework-app-skills-20261230
---

# Ink — a React TUI for real terminals

One job: an interactive command-line application whose
interface is React components rendered as terminal text —
layout by flexbox (Yoga), input by hooks — running anywhere a
real terminal and Node run, and packaged so a user can install
it without a checkout. This skill composes
`dev-typescript-tiger-style-apply-tiger-style` for the code
standard and `dev-typescript-testing-write-tests` for the test
idiom; domain logic follows the same framework-free discipline
as `dev-typescript-fullstack-build-apps`.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes | npm package (`bin` entry) or a bundled single-file executable; runs in Windows Terminal / PowerShell / cmd with a real TTY | Terminal UI — needs a terminal emulator; not a GUI app |
| Linux x86_64 | Yes | npm package or single-file executable (x64) | Terminal UI |
| Linux aarch64 | Yes | npm package or single-file executable (arm64) | Terminal UI; the executable route must be built for arm64, not assumed |
| Android | No | None | Not an app target: the TUI can be run inside a terminal emulator app (e.g. Termux) by a technical user, which is a terminal session, not an Android app. Phone apps: `dev-typescript-react-native-build-apps` |

## Scaffold

By hand — this is the route of record. The old scaffolder
is not: `create-ink-app` (3.0.2, the package behind
`pnpm create ink-app`) still pins ink ^4.1.0 / react ^18 in
both its JavaScript and its `--typescript` forms, lays the
project out under `source/` (`source/cli.js` or
`source/cli.tsx`), and under pnpm its prettier step exits 1
while it leaves a `package-lock.json` beside the pnpm flow.
Live Ink is 8.x (Node >=22, React >=19.3). Do not start
from it.

pnpm is not assumed to be on PATH. Bootstrap it once per
machine, pinned, before any step below:

```bash
npm install -g pnpm@10.34.10
# That first form can exit 0 yet leave pnpm off PATH when the
# npm global prefix is ~/.local (its bin is often not on PATH);
# on such a machine the prefixed form below is the expected
# route, not a fallback surprise — install into the user
# prefix and put ~/.local/bin on PATH:
#   npm install -g --prefix ~/.local pnpm@10.34.10
# or, where the Node install ships Corepack:
#   corepack enable && corepack prepare pnpm@10.34.10 --activate
pnpm --version   # must print 10.34.10 before continuing
```

The project then pins that same version in the
`packageManager` field of `package.json`.

```bash
mkdir <app-name> && cd <app-name>
pnpm init
pnpm add ink@^8 react@^19.3
pnpm add -D typescript @types/react @types/node vitest ink-testing-library
```

(ink-testing-library 4.x is the line that pairs with Ink
8.) Write `tsconfig.json`:

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "jsx": "react-jsx",
    "strict": true,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "rootDir": "./src",
    "outDir": "dist"
  },
  "include": ["src"]
}
```

`rootDir` is explicit on purpose: an unpinned
`pnpm add -D typescript` installs TypeScript 7 (7.1.2,
npm's `latest` line), which no longer infers it — the
verbatim build fails with TS5011 ("'rootDir' must be
explicitly set") and emits nothing. Naming it also fixes
the output layout: the entry lands at `dist/cli.js`, the
`bin` target below.

And in `package.json`: `"type": "module"`,
`"bin": { "<app-name>": "dist/cli.js" }`, and the scripts
`"build": "tsc"` and `"test": "vitest run"`. Pin Node 22
or newer in `.nvmrc` (Ink 8's floor) and `packageManager`
in `package.json`; one pnpm lockfile. Layout (authored by
this scaffold, so it is the layout of record):

- `src/cli.tsx` — the entry: parses arguments (bounded,
  validated), calls `render(<App />)`, owns exit codes. This
  file is the `bin` target and carries the shebang.
- `src/App.tsx` and `src/components/` — the Ink tree: `<Box>`
  layout, `<Text>` output, `<Static>` for completed items that
  must not re-render.
- `src/core/` — framework-free logic: state machines, data
  transforms, I/O adapters behind interfaces. No Ink or React
  imports here; the core is testable without a terminal.
- `src/hooks/` — app-level hooks over Ink's `useInput`,
  `useApp`, `useStdout`, `useWindowSize`, `useFocus`.
- Tests beside the code as `*.test.tsx` / `*.test.ts`.

## Build, run, test loop

- Develop: `pnpm exec tsc --noEmit`, then run the built entry
  (`node dist/cli.js`) in a real terminal. A pipe is not a
  terminal: Ink needs raw mode for interactive input, so
  interactive behaviour is only proven on a TTY (or the test
  harness below).
- Test: vitest with `ink-testing-library` — render the tree to
  a fake terminal, send stdin keystrokes, assert on the frames
  (`lastFrame()`), on stdout writes, and on exit behaviour.
  Core logic is tested as plain functions. Tests land with each
  feature, half validation (renders, navigates, completes the
  task) and half adversarial (terminal resized mid-render,
  escape sequences and pasted text in input, EOF on stdin,
  non-TTY stdout, huge lists) per the project split.
- Rendering is bounded: lists are windowed to the terminal
  height, frame output is capped, and `<Static>` keeps
  finished output out of the render loop.

## Cross-compilation per platform

Ink itself is architecture-independent JavaScript; the
per-platform work is the Node runtime it rides on and the
executable packaging.

- **npm route (default):** publish or install the package with
  its `bin` entry; the user's pinned Node runs it. Identical
  artefact for Windows, Linux x86_64 and Linux aarch64.
- **Single-file executable route (Node SEA, exact steps):**
  bundle the app to one self-contained ESM file, embed it
  in a SEA blob as an asset behind a small CommonJS
  launcher, copy the target's own Node binary, and inject
  the blob into the copy with postject. Per target, run on a
  machine (or CI runner) of that target's OS and
  architecture — the binary copied in step 3 is the binary
  the artefact runs on:

  ```bash
  pnpm add -D tsup postject react-devtools-core
  # react-devtools-core is Ink's optional devtools peer (only
  # loaded when DEV=true); the bundler must still resolve it,
  # so it is installed for the bundle step.
  # 1. Bundle to ONE self-contained ESM file. tsup 9 has no
  #    --outfile flag (output is the outDir plus the entry's
  #    name) and no CLI --no-external; both live in
  #    tsup.config.ts, at the project root:
  #      import {defineConfig} from 'tsup';
  #      export default defineConfig({
  #        entry: ['src/cli.tsx'], format: ['esm'],
  #        target: 'node22', outDir: 'dist-sea',
  #        outExtension: () => ({js: '.mjs'}),
  #        splitting: false,
  #        banner: {js: "import {createRequire} from 'node:module'; const require = createRequire(import.meta.url);"},
  #        noExternal: [/.*/],
  #      });
  #    noExternal [/.*/] is the self-contained part: ink,
  #    react and every transitive dependency are inside the
  #    bundle — a bundle that still require()s ink dies in
  #    the SEA with ERR_UNKNOWN_BUILTIN_MODULE: ink. The
  #    format is ESM, not CJS: Ink 8 and yoga-layout use
  #    top-level await, which a CJS bundle cannot express;
  #    the createRequire banner lets the bundled CommonJS
  #    dependencies use require; splitting is off because
  #    the SEA embeds exactly the files it is told about.
  pnpm exec tsup        # writes dist-sea/cli.mjs
  # 2. A SEA main script always runs as CommonJS, so the
  #    ESM bundle is embedded as an asset and a tiny CJS
  #    launcher is the main script. sea-launcher.cjs:
  #      const {getAsset} = require('node:sea');
  #      const {mkdtempSync, writeFileSync, rmSync} = require('node:fs');
  #      const {tmpdir} = require('node:os');
  #      const {join} = require('node:path');
  #      const {pathToFileURL} = require('node:url');
  #      const dir = mkdtempSync(join(tmpdir(), '<app-name>-sea-'));
  #      const file = join(dir, 'cli.mjs');
  #      writeFileSync(file, getAsset('cli.mjs', 'utf8'));
  #      process.on('exit', () => rmSync(dir, {recursive: true, force: true}));
  #      import(pathToFileURL(file).href).catch((err) => { console.error(err); process.exit(1); });
  #    The bundle keeps its .mjs name in the temp dir:
  #    outside the package a .js file would load as CJS.
  #    sea-config.json, at the project root:
  #      { "main": "sea-launcher.cjs",
  #        "output": "dist-sea/sea-prep.blob",
  #        "disableExperimentalSEAWarning": true,
  #        "useSnapshot": false, "useCodeCache": true,
  #        "assets": { "cli.mjs": "dist-sea/cli.mjs" } }
  node --experimental-sea-config sea-config.json
  # 3. copy the target's Node binary (node.exe on Windows)
  cp "$(command -v node)" dist-sea/<app-name>
  # 4. inject the blob; the sentinel fuse string is Node's
  #    published SEA constant, copied verbatim
  pnpm exec postject dist-sea/<app-name> NODE_SEA_BLOB dist-sea/sea-prep.blob \
    --sentinel-fuse NODE_SEA_FUSE_fce680ab2cc467b6e072b8b5df1996b2
  # 5. launch it on the target before calling it verified
  ./dist-sea/<app-name>
  ```

  On macOS, remove the copied binary's signature before
  step 4 and re-sign ad hoc after it (`codesign
  --remove-signature`, then `codesign --sign -`); Windows
  signing is user-side as below. `win-x64`, `linux-x64`,
  `linux-arm64` are separate builds, each produced for its
  own architecture — an x64 executable renamed for arm64 is
  a fraud this skill does not commit.
- **Windows traps:** raw-mode and key handling differ across
  Windows Terminal, PowerShell and legacy conhost; ANSI colour
  support is terminal-dependent — detect colour support, never
  assume it; line endings in fixtures.
- **Linux aarch64 traps:** the SEA blob is platform-neutral,
  but the binary it is injected into is not — the arm64
  build copies and injects into an arm64 Node binary, on
  arm64; terminal behaviour is otherwise the same code path
  as x86_64.
- **Signing:** npm packages are published under the project's
  npm identity; Windows executables are unsigned unless the
  user signs them as a distribution act, and are labelled
  accordingly. No Android signing exists — no Android artefact
  exists.

## Project defaults

Tiger Style: explicit contracts at the argument and I/O
boundaries, named `*_MAX` bounds on list sizes, frame sizes
and input lengths, typed errors, deterministic exit codes.
Ponytail: the core stays framework-free so the TUI is a thin
skin; no speculative plugin system. Tests from day one in the
project split. Toolchain pinned; a Nix pin, where the project
uses one, lives in the app repo, never in this skill.

## Dynamic tool loading

Default surface: shell, editor, `tsc`, vitest with
ink-testing-library. Packaging tools (bundler, SEA tooling)
load only when a distribution artefact is being built.

## Gate

- `pnpm install --frozen-lockfile` succeeds.
- `pnpm exec tsc --noEmit` clean; `pnpm exec vitest run` green,
  including frame assertions from ink-testing-library.
- The built entry runs in a real terminal on the host: renders,
  takes input, exits 0 on the success path and non-zero on the
  failure path.
- Each distributed executable is reported per target as
  launched-and-verified or built-but-unrun.

## Pitfalls

- **Testing only through pipes** — raw mode, focus and resize
  never engage. Catch: ink-testing-library frames plus one
  real-TTY run in the gate.
- **Unbounded rendering** — a 100k-row list re-rendered per
  keystroke. Catch: windowing, `<Static>`, named frame bounds.
- **Logic in components** — untestable without a terminal.
  Catch: framework-free core, thin components.
- **Claiming Android** — a Termux session is not an app.
  Catch: the platform table; route phone work to React
  Native.
- **One executable for all architectures** — Catch: per-target
  builds, each launched on its target.
- **A bundle that only looks bundled** — tsup's defaults
  externalise the package's dependencies, so the "bundle"
  still `require("ink")` and the SEA executable dies with
  `ERR_UNKNOWN_BUILTIN_MODULE: ink`. Catch: `noExternal`
  in `tsup.config.ts`, and run the produced executable —
  not just the bundle — before calling the route done.
## Outputs

- Artefact: the Ink TUI in the project's own tree — entry, components, and the framework-free core — plus the distribution artefact per target: the npm package or the per-architecture single-file executable.
- Verification: `tsc --noEmit`, the vitest run including ink-testing-library frame assertions, and one real-terminal run of the built entry per target claimed, with exit codes on the success and failure paths.
- Failure output: the failing gate's log excerpt and the named pitfall it matches, reported before any retry; an executable not launched on its target is reported as built-but-unrun.
