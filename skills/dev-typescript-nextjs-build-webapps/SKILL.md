---
name: dev-typescript-nextjs-build-webapps
description: >-
  Build a web application with Next.js and TypeScript using the
  App Router: Server Components by default, route handlers and
  Server Actions with runtime validation at every boundary,
  vitest and Playwright tests from day one, and a production
  build that runs as a Node server on Windows and on Linux
  x86_64 and Linux aarch64 hosts, or as a static export where
  the app honestly fits one. Next.js produces no native Android
  app; on Android the webapp is reached in a browser or as an
  installable PWA. Use when scaffolding, extending, or deploying
  a Next.js webapp. Trigger keywords: Next.js, App Router,
  Server Components, route handler, Server Action, standalone
  output, static export, PWA, webapp.
license: MIT
metadata:
  origin_lane: framework-app-skills-20261230
---

# Next.js — a server-rendered webapp

One job: a full-stack web application in TypeScript on the
Next.js App Router — React UI, server rendering, route handlers
and data access in one repo — deployed as a running server (or
an honestly static export) and reached through a browser on
every platform. This skill composes
`dev-typescript-fullstack-build-apps` for the project layering
and contracts discipline, `dev-typescript-tiger-style-apply-tiger-style`
for the code standard, and `dev-typescript-testing-write-tests`
for the test idiom.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes (host) | The production build run under Node on Windows; no installer — a webapp is deployed, not installed | Server host, not a desktop app |
| Linux x86_64 | Yes (host) | Production build (standalone Node server) or static export served by any static host | Primary deployment host |
| Linux aarch64 | Yes (host) | Same build run under Node on arm64; native dependencies must exist for arm64 | Server host; watch native-module and image-pipeline arch traps |
| Android | No native app | The webapp in the phone's browser, optionally installed as a PWA (manifest + service worker) | Browser/PWA only — no APK/AAB exists. A store app means `dev-typescript-react-native-build-apps` (native) or `dev-typescript-capacitor-build-apps` (WebView wrapper, labelled) |

## Scaffold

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
pnpm create next-app@latest <app-name> --typescript --app --eslint --src-dir
cd <app-name>
pnpm install
```

Pin Node in `.nvmrc` and `packageManager` in `package.json`;
one pnpm lockfile. create-next-app fills every option you do
not pass with its current defaults (today that silently adds
Tailwind CSS, Cache Components and an `AGENTS.md`): pass
flags explicitly for anything the brief decides, and read
the generated `next.config.ts` before editing it — the
defaults it carries are part of the project. Layout:

- `src/app/` — routes: `page.tsx`, `layout.tsx`,
  `route.ts` handlers, `loading`/`error` boundaries. Server
  Components by default; `"use client"` only where interaction
  requires it, at the leaf.
- `src/server/` — domain and data access: framework-free rules,
  one module per store, parameterised bounded queries. Imported
  by route handlers and Server Actions, never by client code.
- `src/components/` — UI components; client components receive
  serialisable props only.
- `src/lib/` — shared contracts and runtime schemas (zod or the
  subsystem's validator) used at every boundary.
- `next.config.ts` — `output: 'standalone'` for the server
  deployment of record; config is code and is reviewed as code.

## Build, run, test loop

- Develop: `pnpm dev`. Develop against the same rendering mode
  the page ships with — a page that is static in production and
  dynamic in dev hides its real cost until deploy.
- Test tooling: the scaffold installs neither vitest nor
  Playwright, yet the gate below runs both. Install and
  configure them as a scaffold step:

  ```bash
  pnpm add -D vitest @vitejs/plugin-react jsdom @testing-library/react @testing-library/jest-dom @playwright/test
  pnpm exec playwright install chromium
  ```

  Add `vitest.config.ts` (the React plugin,
  `environment: 'jsdom'`, and a setup file importing
  `@testing-library/jest-dom/vitest`) and
  `playwright.config.ts` (its `webServer` runs the
  production build: `pnpm build && pnpm start`). Only then
  do the gate's test commands exist. The two runners split
  the tree, and the vitest config must say so explicitly:
  unit tests live beside the code under `src/`, Playwright
  specs live in `e2e/` — scope vitest with
  `include: ['src/**/*.{test,spec}.{ts,tsx}']` and
  `exclude: ['**/node_modules/**', 'e2e/**']`. Without that
  scoping vitest also collects the Playwright specs and
  fails them ("Playwright Test did not expect test() to be
  called here"), so the gate can never be green with both
  suites present.
- Test: `pnpm exec tsc --noEmit`; vitest for domain, route
  handlers and components; Playwright for the primary user
  flows against a production build (`pnpm build && pnpm start`),
  not only the dev server. Tests land with each feature, half
  validation, half adversarial (malformed payloads to route
  handlers and Server Actions, unauthenticated access to
  protected routes, oversized inputs) per the project split.
- Every external payload — request bodies, search params,
  webhook deliveries — is validated with a runtime schema at
  the boundary. A TypeScript type is never the validation.

## Cross-compilation per platform

A webapp is not cross-compiled; it is built once and run per
host. The per-platform work is host fitness:

- **Build:** `pnpm build` produces `.next/`; with
  `output: 'standalone'`, `.next/standalone` plus
  `.next/static` and `public/` form the deployable unit that
  runs with `node server.js` — no installer, no bundling of the
  repo.
- **Windows host:** the same standalone build runs under the
  pinned Node on Windows; mind path separators and case
  sensitivity in file lookups (Linux is case-sensitive, the
  Windows dev machine may not have caught it).
- **Linux x86_64 host:** the default deployment. Native
  dependencies (image processing, database drivers) install
  from prebuilds or compile on the host.
- **Linux aarch64 host:** the same build under arm64 Node.
  Traps: native modules without arm64 prebuilds compiling from
  source (toolchain must exist) or failing; the image
  optimisation pipeline's native binaries; Docker-style
  multi-arch images built on x64 silently shipping x64
  artefacts. Run the production build on arm64 and pass the
  Playwright gate there before calling the host supported.
- **Static export** (`output: 'export'`): only where the app
  truly has no server needs — no route handlers with runtime
  behaviour, no Server Actions, no dynamic rendering. Choosing
  it to dodge running a server, then bolting a backend on
  later, is the dishonest route this skill refuses.
- **Signing:** no artefact signing applies to a webapp. Android
  APK signing does not exist here; TLS and deployment
  credentials are the host's concern and live outside the repo.

## PWA — the service worker is a step, not a framework default

Next.js has no built-in service-worker generation: nothing
in the scaffold or the build creates one. A PWA claim
requires all three of these steps, done explicitly:

1. **Manifest:** `src/app/manifest.ts` returning a
   `MetadataRoute.Manifest` — Next serves it at
   `/manifest.webmanifest`.
2. **Service worker:** write `public/sw.js` by hand — an
   install handler that precaches the app shell, a fetch
   handler that is network-first for navigations (falling
   back to a `src/app/~offline/page.tsx` offline page) and
   cache-first for `/_next/static/`. Files in `public/` are
   served at the root by the production build and are part
   of the standalone deployable unit, so the worker is
   served at `/sw.js`.
3. **Registration:** a small client component in the root
   layout calls `navigator.serviceWorker.register('/sw.js')`,
   in production only.

Generated alternative: Serwist, the maintained successor
of the Workbox-based `next-pwa` line — install `serwist`
plus `@serwist/turbopack` (for the default Turbopack build)
or `@serwist/next` (with `next build --webpack`), author
`src/app/sw.ts`, and wire its route/config so the build
emits the worker. One PWA route per project; the gate below
checks the served worker either way.

## Project defaults

Tiger Style: explicit contracts, bounded queries and payloads,
typed errors, no hidden behaviour — applied to route handlers
and Server Actions exactly as to any boundary. Ponytail:
Server Components first, the smallest client surface that
works, no speculative caching layers. Tests from day one in
the project split. Toolchain pinned; a Nix pin, where the
project uses one, lives in the app repo, never in this skill.

## Dynamic tool loading

Default surface: shell, editor, `tsc`, vitest. Playwright loads
for end-to-end work against the production build; database
tooling loads only for migration or data-layer work.

## Gate

- `pnpm install --frozen-lockfile` succeeds.
- `pnpm exec tsc --noEmit` clean; `pnpm exec vitest run` green.
- `pnpm build` succeeds and the standalone server starts;
  Playwright passes against that production build.
- If a PWA is claimed: the manifest and service worker are
  served by the production build and the install prompt path
  is verified in a browser — a PWA is reported as a PWA, never
  as a native app.

## Pitfalls

- **Selling the PWA as a native Android app** — it is the
  webapp in a browser shell the OS provides. Catch: the
  platform table; route store-app requests to React Native or
  labelled Capacitor.
- **Client component creep** — `"use client"` at the root turns
  the app into a SPA with a server costume. Catch: client at
  the leaves, server by default.
- **Types as validation** on route handlers and Server Actions.
  Catch: runtime schema at every boundary.
- **Static export by default** — then discovering the app
  needed a server. Catch: choose the output mode from the
  app's actual server needs, in writing, at scaffold time.
- **Dev-server proof** — Catch: the gate runs against
  `pnpm build && pnpm start`, on the target host architecture.
- **Vitest collecting the Playwright specs** — an unscoped
  vitest config runs `e2e/*.spec.ts` under jsdom and fails
  them. Catch: the `include`/`exclude` split above;
  Playwright specs run only under Playwright.
