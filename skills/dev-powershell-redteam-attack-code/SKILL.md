---
name: dev-powershell-redteam-attack-code
description: >-
  Red-team the user's own PowerShell scripts and modules: adversarial
  testing for command and argument injection through parameters,
  credential exposure in code, logs and transcripts, execution-policy
  and constrained-language misconceptions, remoting and JEA abuse
  surfaces, unsafe path handling, and untrusted deserialization.
  Builds a per-module threat model, runs attacks as Pester harnesses
  against authorised targets only, and records evidence under the
  project security-engagement discipline. Use when attacking,
  hardening-reviewing, or pre-release testing the user's own
  PowerShell code. Trigger keywords: PowerShell red team, command
  injection, Invoke-Expression, credential exposure, PSRemoting, JEA,
  constrained language mode.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# PowerShell red team — attack the user's own code

One job: attack the fences of the user's own flock. This skill is
adversarial testing of PowerShell scripts and modules the user owns
— his automation, his tooling, his modules — run to find the break
before someone else does. It composes the engagement family for
method and bounds (`security-engagement-govern-run` for authorisation
and rules of engagement, `security-redteam-hackerone-run` for
reporting discipline, `security-wstg-run-checklist` and
`security-source-first-audit-run` where they fit); this skill carries
the PowerShell-specific threat model and harness. The code standard
being defended is
`dev-powershell-tiger-style-apply-tiger-style`; every finding maps to
a line of it the code failed.

**Bounds, stated once and binding:** targets are the user's own
code and systems, or systems under a written engagement he holds.
No third-party target, no production tenant, no other user's session
or data. An attack that would touch any of those stops, and the stop
is recorded. Evidence is gathered to prove a flaw exists — the
minimum demonstration, never data exfiltration for its own sake.

## Threat model first

Before any attack runs, write the per-target threat model: entry
points (every exported function's parameters, pipeline input, config
files, environment variables), trust boundaries (caller → module,
module → native command, module → API, remoting endpoint → session),
assets (credentials, tokens, the integrity of state-changing
cmdlets), and the attacker positions worth testing (a caller who
controls parameter values; a hostile file or API response; a lower-
privilege user reaching a remoting endpoint). The full category table
is in [references/threat-model.md](references/threat-model.md).

## Attack surface, in PowerShell terms

- **Command injection through parameters.** Any place a parameter
  value reaches `Invoke-Expression`, a string-built command line, a
  `powershell -Command` / `pwsh -Command` string, or an unquoted
  native argument. Probe with values carrying `;`, `$( )`, backticks,
  quotes, and leading dashes (argument injection against the native
  tool behind the wrapper). A value that executes, or that changes
  which command runs, is a finding.
- **Credential exposure.** Grep and runtime-trace for: plaintext
  secrets in source, parameter defaults, and `.psd1` data; secrets
  written to verbose streams, transcripts, history files, or error
  records; `PSCredential` objects serialized or logged; tokens on
  native command lines (visible in process listings). Any hit is a
  finding with the exact sink named.
- **Execution-policy and language-mode misconceptions.** Code or docs
  that treat execution policy as a security control — it is not one;
  it stops accidents, not attackers. Where the design leans on
  constrained language mode, test what actually enforces it
  (AppLocker/WDAC policy present?) and whether the module still runs
  — and what it exposes — in full language mode.
- **Remoting abuse surfaces.** `Invoke-Command` / `Enter-PSSession`
  targets built from unvalidated input; remoting endpoints the module
  registers or assumes; JEA role capabilities that grant more than
  the visible cmdlets suggest (a JEA session that still reaches a
  file system or a native command is an escape); session
  configurations without transcript or logging.
- **Path and file handling.** Paths from data used without
  `-LiteralPath`; recursive delete or move whose root is computed
  from input and not resolved-and-verified before it runs; unquoted
  paths handed to native tools; writes that follow a caller-supplied
  path out of the intended tree (traversal with `..`, absolute paths,
  reparse points).
- **Untrusted deserialization and input.** `Import-Clixml`,
  `ConvertFrom-Json`, or remoting payloads consumed from files or
  responses the module does not control; script blocks built from
  data (`[scriptblock]::Create` on input is `Invoke-Expression` with
  better PR); module loading from caller-controlled paths
  (`PSModulePath` order, relative dot-sourcing).

## Harness

Attacks run as a Pester suite kept separate from the functional
suite (`Tests/Security/`), so a finding reproduces with one command:
each attack is an `It` that drives the malicious input through the
real exported surface and asserts the safe outcome — the suite is
green when the code defends itself, red where it does not, and a red
attack test is the finding's reproduction. Fixtures are synthetic:
fake credentials that trip a detector if they ever appear in a log,
canary files outside the permitted tree, a local stub API. No attack
runs against a live tenant or a real credential, ever.

## Evidence discipline

Every finding records: the threat-model entry it belongs to; the
exact input and the command that ran it; the observed effect (output,
file, log line) with the artefact kept; the Tiger Style line or
contract violated; and a severity call with its reasoning. A claim
without a reproduction is an opinion and is labelled one. Confirmed
findings hand off as failing attack tests plus the record — the fix
is a separate, test-led change
(`dev-powershell-tdd-drive-development`), re-attacked after.

## Dynamic tool loading

Default surface: `pwsh`, Pester, PSScriptAnalyzer, text search over
the target tree. Load on stated condition only: remoting/JEA tooling
when the threat model names a remoting surface (against a local test
endpoint the run creates and removes); network capture only under an
engagement that names it.

## Gate

- Threat model written and filed with the run record before attacks
  start.
- `Invoke-Pester -Path ./Tests/Security` — every attack executed;
  results reported as counts (attacks run / defended / finding), never
  a bare "looks secure".
- Every finding carries its reproduction artefact; every defended
  category in the threat model names the attack that tested it.
- Run record states the authorised target set verbatim and confirms
  no out-of-bounds system was touched.

## Pitfalls

- **Auditing instead of attacking** — reading code and listing
  worries is `security-source-first-audit-run` work. This skill runs
  inputs and observes effects; a category with no executed attack is
  untested, not clean.
- **Attacking the harness** — a probe that only works because the
  test mocked the boundary proves nothing about the real surface.
  Catch: attacks drive the exported functions with real wiring;
  mocks only replace the outside world (API, file system root).
- **Real secrets as bait** — canaries are synthetic by construction;
  a run that needs a real credential is mis-designed.
- **Scope drift** — a finding in a dependency becomes an excuse to
  probe a third-party service. Catch: record it, stop, hand it to
  the engagement process.
