---
name: dev-powershell-fullstack-build-apps
description: >-
  Build full-stack PowerShell module applications in the estate idiom:
  a manifest-driven module (psd1/psm1, Public/Private layout) with
  advanced-function cmdlets at the entry layer, a domain layer of pure
  functions, a data-access layer wrapping REST and Microsoft Graph calls
  behind one function per operation, packaging for an internal
  repository, and Pester tests wired in from day one under the
  PowerShell Tiger Style standard. Use when creating or extending a
  PowerShell module application, an InTUI-class admin tool, or
  Windows/cross-platform automation meant to be reused rather than run
  once. Trigger keywords: PowerShell module, psd1, psm1, advanced
  function, Invoke-RestMethod, Microsoft Graph, module packaging, InTUI.
license: MIT
compatibility: >
  Requires PowerShell 7 (pwsh) for development and the gate, Pester 5 and PSScriptAnalyzer available, and — for data layers — the target API's auth route named (PSCredential or SecretManagement). Windows PowerShell 5.1 compatibility is a per-module decision, stated in the manifest, never assumed.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# PowerShell full-stack — module applications, estate shape

One job: a PowerShell application in this estate is a **module**, not a
loose script — a manifest, layered functions, a data-access layer that
owns every external call, packaging that another machine can install,
and Pester tests present from the first commit. This is the shape of
the InTUI-class tooling: an admin surface a human drives by hand and
an agent drives to surgical precision through the same cmdlets.

Everything here composes with
`dev-powershell-tiger-style-apply-tiger-style` (the code standard:
strict mode, Stop error contract, bounded work, pipeline of objects)
and `dev-powershell-testing-write-tests` (the test discipline). This
skill decides the application's shape; those decide how each line and
each test is written.

## Project shape

```
<ModuleName>/
  <ModuleName>.psd1        manifest: identity, exports, version
  <ModuleName>.psm1        root: dot-sources the layers, exports Public
  Public/                  exported advanced functions (the cmdlets)
  Private/                 internal helpers, never exported
  Data/                    data-access functions (one per external op)
  Tests/                   Pester tests, mirroring Public/ and Data/
  build.ps1                bounded build: analyze, test, package
```

- The manifest is the contract: `RootModule`, `ModuleVersion`,
  `FunctionsToExport` naming exactly the Public functions — never `*`.
  `Test-ModuleManifest` must pass before anything else runs.
- The root module sets `Set-StrictMode -Version Latest` and
  `$ErrorActionPreference = 'Stop'` once, at load. Every function is an
  advanced function: `[CmdletBinding()]`, typed parameters, validation
  attributes as contracts, `[OutputType()]`, comment-based help.
  State-changing functions declare `SupportsShouldProcess` and honour
  `-WhatIf` / `-Confirm`.

## The layers

1. **Entry (Public/).** The cmdlets a caller — human or agent — uses.
   They validate input, orchestrate, and emit typed objects on the
   pipeline. No formatting cmdlets here; `Format-*` lives only at a
   human display boundary outside the module. A TUI or console front
   end (the InTUI shape) is a thin caller of these functions, never a
   second implementation of the logic.
2. **Domain (Private/).** Pure functions over objects: decisions,
   transformations, bound checks. No external calls, no session state,
   so they are testable without mocks. Keep each function near or
   below the Tiger Style size bound; a function that needs a mock to
   test belongs one layer out.
3. **Data access (Data/).** Every external call — `Invoke-RestMethod`
   against a REST API, Microsoft Graph endpoints, file or registry
   reads — sits behind one function per operation (`Get-DeviceRecord`,
   never one generic `Invoke-Api -Path ...`). That function owns:
   authentication (a `PSCredential` or a SecretManagement lookup, never
   a plaintext token in source, logs, or a command line), paging,
   retry bounds with named constants, `$LASTEXITCODE`-equivalent
   discipline for HTTP status, and conversion of the wire shape into
   the module's own objects. Callers above this layer never see a raw
   response. Execution policy is not a security boundary and is never
   cited as one; deployed modules are signed where the target estate
   requires it.

## Tests from day one

`Tests/` exists in the first commit, not the last. Each Public and
Data function lands with its Pester tests in the same change, split
half validation / half adversarial per
`dev-powershell-testing-write-tests`; data-access functions are tested
against mocked boundary responses, never against a live tenant. A
layer with no tests is not a layer, it is a hope.

## Packaging

- Version in the manifest only, SemVer; the build stamps nothing else.
- `build.ps1` runs, in order, each step bounded and failing the build
  on any finding: `Test-ModuleManifest`, PSScriptAnalyzer at zero
  findings, `Invoke-Formatter` check, the full Pester suite, then
  packaging (`Publish-Module` to the estate's internal repository, or
  a versioned zip of the module folder where no repository exists).
- The packaged module installs clean on a fresh `pwsh -NoProfile`
  session: no profile state, no undeclared module dependencies
  (`RequiredModules` in the manifest names them all).

## Dynamic tool loading

Default surface: `pwsh`, Pester, PSScriptAnalyzer, Invoke-Formatter.
Load on stated condition only: Microsoft Graph SDK cmdlets when the
data layer targets Graph (prefer raw `Invoke-RestMethod` against
Graph endpoints when the SDK is not already present — do not install
the SDK for one call); SecretManagement when the app handles
credentials; a TUI framework only when the brief names an interactive
front end.

## Gate

- `Test-ModuleManifest ./<ModuleName>.psd1` — exits clean.
- `Invoke-ScriptAnalyzer -Path . -Recurse` — zero findings.
- `Invoke-Pester -Path ./Tests` — all tests pass, split reported
  (validation / adversarial counts).
- `./build.ps1` — completes end to end and produces the package.
- Fresh-session check: `pwsh -NoProfile -Command "Import-Module
  ./<ModuleName>.psd1; Get-Command -Module <ModuleName>"` lists
  exactly the manifest's exports.

## Pitfalls

- **A script with ambitions** — logic in a `.ps1` that other code
  dot-sources. Catch: if anything imports it twice, it is a module;
  give it the shape above.
- **The generic fetcher** — one data function taking a path and
  returning raw JSON pushes paging, auth, and error handling into
  every caller. Catch: one function per operation, module objects out.
- **Secrets in the module** — tokens in source, parameter defaults, or
  verbose logs. Catch: SecretManagement / `PSCredential` only, and the
  adversarial tests grep for it.
- **Wildcard exports** — `FunctionsToExport = '*'` exports Private
  helpers by accident. Catch: the fresh-session gate lists exports
  against the manifest by name.
- **Tests at the end** — a module "finished" before `Tests/` exists
  gets tests that ratify its bugs. Catch: tests land with each
  function, per the TDD skill when the work is test-led.

## Guardrails

- Preconditions: an application to build as a module, with its data source and credential route named or explicitly assumed on the record
- Forbidden: delivering a loose .ps1 script as the application; wildcard FunctionsToExport; a generic Invoke-Api fetcher reaching callers with raw responses; a plaintext token in source, a parameter default, or a log line
- Stop conditions: a gate step fails (manifest test, analyzer, Pester, fresh-session exports) — the module does not count until the full gate passes
- Owner-escalation acts: inventing a tenant, endpoint, or credential the brief never gave — the missing facts are named and escalated, never fabricated

## Outputs

- Artefacts: one manifest-driven module: psd1/psm1, Public/Private/Data/Tests layout, and the gate report
- Homes: the module repo under work; packaging targets the internal repository the estate names
- Formats: advanced-function cmdlets at the entry layer, pure domain functions, one Data/ function per external operation returning module objects, Pester tests from day one (half validation, half adversarial)
- Verification: Test-ModuleManifest clean, Invoke-ScriptAnalyzer zero findings, Invoke-Pester green, and a fresh pwsh -NoProfile import listing exactly the manifest's exports
- Failure output: the failing gate step and its output; exports that differ from the manifest are reported as the defect, not trimmed silently
