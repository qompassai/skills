---
name: dev-go-gin-build-webapps
description: >-
  Build a Gin web application or API in Go: thin handlers over
  a framework-free domain layer, bounded parameterised data
  access, templ-generated HTML with htmx for server-rendered
  pages, and one static binary published for Windows and Linux
  x86_64 and aarch64 servers. States that Android is not a Gin
  target. Covers middleware order, graceful shutdown, timeouts
  on every server and client, and the build-and-smoke gate.
  Use when scaffolding, extending, or packaging a Gin webapp
  or API. Trigger keywords: Gin, gin-gonic, templ, htmx,
  Go web API, go:embed, static binary.
license: MIT
compatibility: >
  Requires the Go toolchain at the version go.mod declares (the pinned gin line requires Go 1.26+ per the scaffold pin), the templ CLI at exactly the version of the templ library in go.mod for the server-rendered form, and module pins in go.mod/go.sum. Android is not a Gin target. Builds are pure Go (CGO_ENABLED=0) unless a named CGO dependency forces an exception, which is recorded with its driver and toolchain route.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---

# Gin — build Go web apps and APIs, with templ and htmx

One job: a Gin web application or API — Go handlers that stay thin, over a domain layer with no Gin imports, over bounded data access, shipped as **one static binary** (templates and static assets embedded) that a server runs. Server-rendered pages use templ (`.templ` files compiled to Go) with htmx for partial updates; JSON APIs use Gin's binding/validation at the boundary. The platform cells are server hosts: Windows and Linux run the binary. **Android is not a Gin target** — Go's `GOOS=android` exists for libraries inside native apps, but there is no Gin server artefact for a phone; a phone consumes this API or opens the webapp in its browser. A brief asking to install the Gin app *on* Android is corrected at the table.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes — server host | single static `.exe`, run as a service or scheduled process | Server artefact; clients are browsers / apps |
| Linux x86_64 | Yes — server host | single static binary (`GOOS=linux GOARCH=amd64`), systemd unit | Server artefact; the estate's default host |
| Linux aarch64 | Yes — server host | single static binary (`GOOS=linux GOARCH=arm64`) | Server artefact; pure-Go build unless a CGO dependency says otherwise (see cross section) |
| Android | **No** | — | Not a target. No Gin server artefact runs on a phone. Phones consume the API / browser webapp, or the app is built with `dev-go-fyne-build-apps` |

## Scaffold

```sh
mkdir myapp && cd myapp && go mod init example.com/myapp
go get github.com/gin-gonic/gin@v1.13.0   # pinned; requires Go 1.26+
go install github.com/a-h/templ/cmd/templ@v0.3.1118   # only for the server-rendered form; CLI version must match the templ library in go.mod
```

Layout of record:

```
myapp/
  go.mod  go.sum
  cmd/myapp/main.go        # config, server construction, graceful shutdown — thin
  internal/http/           # Gin engine: routes, middleware, handlers (thin)
  internal/domain/         # rules; no gin imports
  internal/store/          # one module per store; parameterised, bounded queries
  internal/view/           # .templ sources + generated *_templ.go (generated, never edited)
  web/static/              # embedded via go:embed
  internal/http/*_test.go  # httptest against the real engine
```

`templ generate` runs in the build (a `go:generate` line or a build step) — a stale generated file is a build failure class of its own, so generation is never a manual ritual.

## Build, run and test loop

- Inner loop: `go run ./cmd/myapp` with the listen address from the environment; templ changes need `templ generate -watch` alongside, or the generate step in the run script.
- Handler tests use `net/http/httptest` against the real engine (`ServeHTTP` on recorded requests): boundary validation, status mapping and middleware order are all exercised without a port.
- Timeouts are configuration, not defaults: the `http.Server` is constructed explicitly with `ReadHeaderTimeout`, `ReadTimeout`, `WriteTimeout` and `IdleTimeout` set from named constants, and shutdown is `Shutdown(ctx)` on signal with a bounded context.
- Tests: `go test ./...` in the same change as the handler or rule.

Tests land with the code, in the same change, under the estate split — half validation, half adversarial (malformed input, oversized payloads, missing files, hostile paths, wrong-architecture artefacts). `references/framework-docs.md` distils the primary documentation this skill was built from; work from it when the network is down.

## Cross-compilation per platform

A Gin app is a Go binary; the cross story is Go's, with one caveat class (CGO dependencies).

- **Linux x86_64:** `CGO_ENABLED=0 GOOS=linux GOARCH=amd64 go build -trimpath -o dist/myapp-linux-amd64 ./cmd/myapp` — plus the systemd unit and reverse-proxy notes in the repo's deploy files. Static assets and templates are already inside the binary (`go:embed`, templ-generated Go), so the artefact is the whole deployment.
- **Linux aarch64:** `GOARCH=arm64`, same command shape. Verify with `file`.
- **Windows:** `GOOS=windows go build -o dist/myapp.exe ./cmd/myapp`; run under a service wrapper of the brief's choosing. State the hosting form in the brief — Gin does not integrate with IIS; a reverse proxy in front is the Windows pattern too.
- **The CGO caveat:** if the store layer pulls a CGO driver (the classic `mattn/go-sqlite3`), `CGO_ENABLED=0` builds fail and cross builds suddenly need target C toolchains — the Fyne/Wails trap arriving through the back door. Prefer the pure-Go driver (`modernc.org/sqlite`) and let the gate's `CGO_ENABLED=0` build police the choice.
- **Android:** no build exists; see the platform table.
- Release mode is explicit: `GIN_MODE=release` in deployment, debug mode never in production (it logs routes and relaxes nothing you want relaxed). Trusted proxies are configured (`SetTrustedProxies`) — behind a proxy, the default trust-all reads client IPs from forwarded headers anyone can set.

## Estate defaults

- Code standard: Tiger Style via the sibling tiger-style skill named in the touch map; ponytail — the smallest change that solves the problem, nothing speculative.
- Compose, do not restate, the language sibling family: the fullstack, testing, TDD and red-team skills for this language carry the general build, test and adversarial idiom.
- Tests are wired from day one, half validation / half adversarial. A layer or platform route with no tests is reported as untested, never as passing.
- Toolchains are pinned in the repo (lockfiles, SDK/toolchain pins, a Nix flake where the estate pins the toolchain); nothing is installed globally.
- Bounded work: every loop, retry, queue, payload and build-matrix entry carries a named maximum. Gate commands are bounded and report the numbers from the run that produced them.

## Gate

- `go vet ./...` and `go test ./...` green (httptest integration tests included), reported from the run.
- `templ generate` produces no diff against the committed generated files (or generation is a build step and the build is green).
- All three server artefacts build with `CGO_ENABLED=0`; `file` matches each claim. A CGO-forced exception is named in the build record with its driver and its toolchain route — never silent.
- The linux-amd64 artefact starts on a test port in the gate and answers its health route and one primary route; shutdown on SIGTERM completes within the bounded context.

## Pitfalls

- **Fat handlers** — rules and SQL in handlers. Catch: handler validates, calls the domain, maps the result; the domain imports no Gin.
- **Default http.Server** — `router.Run` with no timeouts is a slowloris invitation. Catch: explicit server with named timeout constants and graceful shutdown.
- **Trust-all proxies** — client-IP spoofing behind any proxy. Catch: `SetTrustedProxies` with the real proxy set.
- **CGO through the store layer** — a driver choice quietly converting a static-binary project into a toolchain project. Catch: pure-Go drivers; the `CGO_ENABLED=0` gate build.
- **Editing generated templ output** — the next `templ generate` erases the fix. Catch: generated files are read-only in review; changes go in `.templ` sources.
- **Binding without bounds** — request bodies and list endpoints unbounded. Catch: body size limits, pagination bounds and validation at the boundary, with adversarial tests for each.

## Guardrails

- Preconditions: the platform table is settled first — server hosts only, Android marked not-a-target — and handlers are kept thin over a framework-free domain layer from the first endpoint.
- Forbidden: Gin imports in the domain layer; unbounded request bodies, timeouts missing on servers or clients, or middleware order changed without the record; shipping a binary whose embedded templates were generated by a mismatched templ CLI version; claiming an Android artefact for a Gin server.
- Stop conditions: vet or tests fail, templ generate diffs against the committed generated files, a claimed artefact does not build with CGO_ENABLED=0, or the smoke run does not answer its health and primary routes and shut down within the bounded context — the release stops at that line.
- Owner-escalation acts: choosing deploy hosts and credentials, accepting a CGO-forced exception, and accepting an unbuilt platform as a limitation are the Owner's acts; this skill builds inside the gates and names failures.

## Outputs

- Artefacts: the Gin web application or API — thin handlers, framework-free domain layer, bounded parameterised data access, templ-generated HTML with htmx where server-rendered, templates and assets embedded — as one static binary per claimed server platform, plus the gate report.
- Homes: the project tree; release artefacts in the project's release tree; the gate report in the calling lane's record.
- Formats: go vet and go test (httptest integration tests included), templ generate with no diff, CGO_ENABLED=0 builds per platform with `file` checks, and a smoke run of the linux-amd64 artefact on a test port answering its health route and one primary route with bounded SIGTERM shutdown.
- Verification: the Gate: vet and tests green, templ generation clean, all claimed artefacts built and architecture-checked (any CGO exception named with its driver and route), and the smoke run passing as stated.
- Failure output: the failing line named with its output — a templ diff, a mismatched `file` result, a failed smoke route — never a release described as shipped on partial evidence.
