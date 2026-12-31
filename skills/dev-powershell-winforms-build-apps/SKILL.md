---
name: dev-powershell-winforms-build-apps
description: >-
  Build a Windows desktop GUI tool as a PowerShell script driving .NET Windows Forms: three-part scaffold separating testable logic from form construction and handlers, explicit -STA launchers, the Windows PowerShell 5.1 versus PowerShell 7 runtime choice, Pester and PSScriptAnalyzer gates, and honest packaging as script plus launcher with PS2EXE-style wrappers labelled as wrappers. States that Linux x86_64, Linux aarch64 and Android are not targets, with reasons. Use when building or packaging a PowerShell WinForms tool. Trigger keywords: PowerShell WinForms, System.Windows.Forms, Add-Type Forms, pwsh -STA, PS2EXE, Windows GUI script.
license: MIT
compatibility: >
  Requires Windows with .NET Windows Forms: Windows PowerShell 5.1 or PowerShell 7 on Windows, launched -STA, with Pester and PSScriptAnalyzer for the gate. Linux (any architecture) and Android are not targets — no Windows Forms runtime exists there. PS2EXE-style wrapping is optional packaging, never a runtime substitute.
metadata:
  origin_lane: framework-app-skills-20261230
  content_label: sfw
---


# PowerShell + WinForms — build Windows desktop GUI tools

One job: a Windows desktop GUI written as a PowerShell script
that drives .NET Windows Forms — `Add-Type -AssemblyName
System.Windows.Forms`, a Form, controls, event handlers, and a
message loop — packaged honestly for Windows users. This is
the estate route for small internal Windows tools and admin
GUIs, not a cross-platform app framework. It composes
`dev-powershell-fullstack-build-apps` and
`dev-powershell-tiger-style-apply-tiger-style`. The scaffold
source of truth is the programme framework spec for this skill.

## Platform table

| Platform | Supported? | Artefact | Honesty label |
|---|---|---|---|
| Windows | Yes | The `.ps1` tool plus a launcher, or a PS2EXE-wrapped `.exe` (see Packaging honesty) | Native .NET Windows Forms on Windows only |
| Linux x86_64 | No — not a target | — | Windows Forms is a Windows-only .NET API; PowerShell running on Linux does not change that. A Linux GUI belongs to another skill (for example a Qt, GTK or web skill) |
| Linux aarch64 | No — not a target | — | Same reason as x86_64: no Windows Forms runtime exists for Linux on any architecture |
| Android | No — not a target | — | No Windows Forms or PowerShell desktop runtime on Android. A phone form belongs to a phone skill; do not present a remote-desktop or web wrapper as the app |

## Scaffold

No generator exists; scaffold by hand:

```text
mytool/
  MyTool.ps1        -- the tool: form construction + handlers + logic functions
  MyTool.Tests.ps1  -- Pester tests for the logic functions
  Start-MyTool.cmd  -- launcher pinning the runtime and -STA (see below)
  README.md         -- runtime requirement stated in the first lines
```

Structure the script in three parts, in order: (1) pure logic
functions that take parameters and return values and never
touch a control; (2) form construction; (3) event handlers
that read controls, call the logic functions, and write
results back. Only part (1) is testable headlessly, which is
why the split is the scaffold, not a style preference.

Make part (1) separately loadable with a load guard: parts
(2) and (3) — including the `Add-Type -AssemblyName
System.Windows.Forms` call — sit behind an entry check, and
run only on direct invocation:

```powershell
# Parts (2)+(3): form construction and handlers.
# Skipped when the file is dot-sourced (which is how the
# Pester tests load part (1)): dot-sourcing sets
# $MyInvocation.InvocationName to '.'.
if ($MyInvocation.InvocationName -ne '.') {
    Add-Type -AssemblyName System.Windows.Forms
    # ... build the form, wire the handlers ...
    [System.Windows.Forms.Application]::Run($form)
}
```

The test file loads the logic the same way, as its first
line: `. $PSScriptRoot\MyTool.ps1`. Without the guard,
loading the script to test the logic would construct the
form — which throws on Linux (no WinForms there) and blocks
on `Application::Run` on Windows — so the guard is what makes
the Linux partial gate below runnable against this scaffold.

## Build, run, test loop

- Run (Windows PowerShell 5.1, STA by default):
  `powershell -STA -ExecutionPolicy Bypass -File .\MyTool.ps1`
  — the bypass is per-process and names the file; it is not a
  machine policy change.
- Run (PowerShell 7 on Windows): `pwsh -STA -File .\MyTool.ps1`.
  Do not assume the apartment state: WinForms requires a
  single-threaded apartment, hosts differ, so the launcher
  always passes `-STA` explicitly on both runtimes.
- Test: `Invoke-Pester` over the logic functions (the test
  file dot-sources `MyTool.ps1`; the load guard above keeps
  that to part (1) only), wired from
  day one — half validation (known inputs, formatting, file
  round-trips) and half adversarial (empty and null input,
  paths with spaces and unicode, missing files, permission
  errors, oversized input). GUI behaviour itself is verified
  by a scripted run: launch, drive the form through its main
  flow, close cleanly.
- Form code: `EnableVisualStyles()` before creating controls,
  `[System.Windows.Forms.Application]::Run($form)` (or
  `ShowDialog()`) as the loop, long work off the UI thread
  (runspaces or jobs) with results marshalled back — a frozen
  form is the defect this rule exists to prevent.

## Cross-compilation per platform

There is none, and the skill says so rather than inventing a
route: Windows Forms exists only in .NET on Windows. The
per-platform work is the Windows runtime form:

**Choose the runtime deliberately.** Windows PowerShell 5.1
runs on .NET Framework: `Add-Type -AssemblyName
System.Windows.Forms` loads the Framework WinForms, present on
every supported Windows. PowerShell 7 runs on modern .NET:
WinForms is available on Windows only, and the script must be
written against the modern .NET surface (no .NET Framework-only
APIs). Pick one runtime per tool, state it in the README and
the launcher, and test on that runtime — a script proven on
5.1 is not proven on 7.

**Packaging honesty.** The distributable artefact is the
script plus its launcher; that is a complete, honest package.
PS2EXE-style wrappers exist (the community PS2EXE module wraps
a script into an `.exe`): know what they are — the wrapper
embeds the script and still needs PowerShell and .NET on the
target, compiles only PowerShell 5.1-compatible scripts, and
produces a .NET Framework binary even when driven from
PowerShell 7. A wrapper is a convenience launcher, never a
compiled native app, and it is never described as one.

The wrap route, when a wrapper is wanted (Windows host):

```powershell
Install-Module -Name ps2exe -Scope CurrentUser
Invoke-PS2EXE -inputFile .\MyTool.ps1 -outputFile .\MyTool.exe -STA -noConsole
```

The two wrap flags are part of the command, not options to
discover later: `-STA` sets the wrapped exe's own apartment —
the launcher's `-STA` does not carry into the exe, and a
wrapper built without it runs under the wrapper's default
apartment, which is the Missing-STA failure class below in
wrapped form — and `-noConsole` makes the exe a Windows GUI
executable with no console window behind the form. A naively
wrapped WinForms exe (neither flag) shows a console window
and risks the apartment failure the `.ps1` launcher was
careful to avoid.

Wrapping is not source protection: PS2EXE stores the script
in clear text inside the exe, and anyone can extract it —
`MyTool.exe -extract:MyTool.ps1` is a built-in route. Never
embed a password, key or other secret in a script you wrap
(or ship as a `.ps1`); the exe hides nothing.

Antivirus false positives on wrapped exes are a known cost;
the script form has no such problem. Code signing of any
distributed exe is Owner-side.

**Linux and Android.** Not applicable, per the platform
table. The correct response to "also ship it on Linux/Android"
is the alternative skill for that platform, not a port claim.

## Estate defaults

Tiger Style through
`dev-powershell-tiger-style-apply-tiger-style`: `Set-StrictMode`,
explicit parameters, no aliases in scripts, every loop and
retry bounded by a named constant, errors as terminating
errors the caller can catch — never silent `SilentlyContinue`
on the path that matters. Ponytail: one script, no module
scaffolding until a second tool needs the same logic.
PSScriptAnalyzer runs in the gate. Free tooling only; PS2EXE,
when used at all, is the free community module, named as such.

## Gate

Bounded, on a Windows host:

```powershell
Invoke-Pester -Path .\MyTool.Tests.ps1
Invoke-ScriptAnalyzer -Path .\MyTool.ps1 -Severity Error,Warning
powershell -STA -File .\MyTool.ps1   # scripted smoke: opens, main flow, closes
```

On a non-Windows host the gate is honestly partial: Pester and
the analyzer can run under PowerShell 7 on Linux for the logic
functions, and the form itself is reported unrun — a Linux
pass never proves the Windows GUI.

## Pitfalls

- **Missing STA** — the form fails, hangs or throws apartment
  errors under a host that defaults to MTA (runspaces,
  scheduled tasks, some PowerShell 7 hosts). Catch: `-STA` in
  every launcher, `-STA -noConsole` in every PS2EXE wrap, and
  never create controls from a non-STA runspace.
- **Runtime confusion** — testing on 5.1, shipping to a 7-only
  machine (or the reverse) and meeting missing APIs. Catch: one
  runtime per tool, named in README and launcher.
- **Logic inside handlers** — untestable, unreusable, and the
  usual cause of "the GUI works but the tool is wrong". Catch:
  the three-part scaffold; handlers only adapt.
- **Frozen UI** — long work on the UI thread stops the message
  loop. Catch: background runspace/job plus a progress control.
- **Wrapper oversold** — a PS2EXE exe presented as compiled,
  as removing the PowerShell dependency, or as protecting the
  source (the script sits in the exe in clear text and is
  extractable with `-extract:`). Catch: the packaging
  honesty paragraph, repeated in the tool's README.
- **Execution policy as a machine change** — Catch: per-process
  `-ExecutionPolicy Bypass -File <named script>` only.

## Guardrails

- Preconditions: a Windows host with the named runtime (5.1 or pwsh 7 on Windows), launched -STA, and the tool's logic separable from its form construction
- Forbidden: claiming Linux or Android as targets; labelling a PS2EXE wrapper a compiled application; presenting wrapping as source protection (the script sits in clear text inside the exe); putting testable logic inside event handlers where the gate cannot reach it
- Stop conditions: the form cannot be built or the gate fails on the target runtime — report against that runtime, never against a different one
- Owner-escalation acts: signing the wrapped exe and choosing the runtime an estate tool standardises on — Owner-side acts, named in the packaging output

## Outputs

- Artefacts: the .ps1 tool in its three-part scaffold (logic, form construction, handlers), its launcher, and the packaging statement
- Homes: the tool's repo under work; the launcher beside the script it launches
- Formats: script plus explicit -STA launcher as the primary artefact; any PS2EXE output labelled a wrapper, with the PowerShell and .NET runtime requirement stated in the README
- Verification: Pester green on the separated logic, PSScriptAnalyzer clean, and a launch run on the named runtime reported
- Failure output: the failing gate step or launch failure on the named runtime; a wrapper that was not produced is reported as script-only, never as packaged
