# Next.js — distilled framework docs

Source: Next.js documentation (nextjs.org/docs — getting
started, App Router guides, deployment, progressive web apps).
Version distilled: Next.js 16 docs track (App Router), as
consulted 2026-12-30. A distillation, not a copy; re-distil
when the track moves.

## Build system

- One build (`next build`) compiles the whole app: Server
  Components render on the server, client components ship as
  browser JavaScript, route handlers become server endpoints.
  React is handled per-router: the App Router builds on React
  canary/stable features as the docs describe.
- Output modes are the packaging decision:
  - default Node server output — a server runs the build;
  - `output: 'standalone'` — a minimal self-contained server
    folder (`.next/standalone` with its own `server.js`),
    traced to only the files the app uses; `.next/static` and
    `public/` are copied beside it;
  - `output: 'export'` — a fully static site; route handlers
    with runtime behaviour, Server Actions and dynamic
    rendering do not exist in this mode.

## Platform model

- Next.js targets the web platform. The "platforms" are hosts
  that run Node (or a static file server for exports):
  Windows, Linux x86_64, Linux aarch64 all run the same build.
  Nothing is compiled per-OS; per-host fitness is about Node
  version and native dependencies (image optimisation,
  database drivers) existing for that architecture.
- Android is not a target. On a phone the app is a web page;
  with a web app manifest (`app/manifest.ts`) and a service
  worker it becomes an installable PWA — the browser's shell,
  the browser's limits, no store artefact, no native APIs
  beyond what the web platform exposes. The framework creates
  neither artefact: the manifest is an `app/manifest.ts`
  route, and the service worker is a hand-written
  `public/sw.js` or a Serwist-generated worker — an explicit
  step in the skill, never a build default.

## Packaging

- Deployment unit (standalone): `.next/standalone/` +
  `.next/static/` + `public/`, started with `node server.js`,
  port from the environment. Static export: the `out/` folder
  served by any static host or CDN.
- No installer, no code signing, no store submission exists
  for a webapp; TLS terminates at the host or its proxy.

## Signing

- Not applicable to artefacts. The signing-shaped concerns are
  deployment credentials and TLS certificates, both host-side
  and kept out of the repo.

## Traps distilled

- Rendering modes are per-route decisions with production
  consequences: a route is static, dynamic, or streamed based
  on the APIs it touches (cookies, headers, uncached fetches);
  the build output table is the ground truth — read it.
- Server Actions are POST endpoints with a public surface:
  they need the same authentication, authorisation and input
  validation as any route handler, inside the action itself.
- Environment variables: only `NEXT_PUBLIC_`-prefixed values
  reach the browser, and they are inlined at build time —
  a "secret" with that prefix is published, and changing one
  means rebuilding.
- A PWA claim with no service-worker step behind it: the
  manifest alone does not make the app installable, and no
  Next.js build emits a worker on its own.
- Caching defaults (fetch cache, route cache, client router
  cache) differ per layer; stale-content bugs are usually a
  cache layer the author did not know was on. Name the cache
  behaviour per route instead of discovering it.
