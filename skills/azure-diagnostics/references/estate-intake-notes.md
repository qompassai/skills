# Project intake notes — azure-diagnostics (project-authored file)

This file is the project's own intake record. It is NOT upstream content; every
other file in this skill directory is an unmodified copy of the upstream
artefact named below.

## Provenance

- Upstream repo: github.com/microsoft/azure-skills
- Upstream path: `skills/azure-diagnostics/` (canonical; a byte-identical
  mirror exists upstream under `.github/plugins/` — the `skills/` path is the
  one intaken)
- Upstream commit: c41c3addb1be8594bdc092ec192dfbafcfa67994
- skills.sh URL: https://skills.sh/microsoft/azure-skills/azure-diagnostics
- Licence: MIT (Copyright 2025 Microsoft Corporation, per the repo LICENSE
  copied into this skill directory as `LICENSE`)
- Upstream version: SKILL.md frontmatter metadata version "1.2.16",
  author Microsoft
- Bundle contents copied verbatim: SKILL.md, references/ (6 files),
  troubleshooting/ (~35 files), scripts/ (12 files, .sh + .ps1)

## Content assessment

Read-oriented Azure production diagnostics: a systematic diagnosis flow
(identify symptoms, check Resource Health, review logs, analyse metrics,
investigate recent changes), per-service troubleshooting guides for
Container Apps, App Service, Function Apps, AKS, Compute/VM connectivity and
Messaging (Event Hubs / Service Bus), a KQL query library, and bundled
diagnostic collection scripts (az / kubectl based). Coordinator's content
read at intake found no destructive commands in the scripts — they are
read-oriented diagnostic collection; one error string mentions credentials.
The content also covers VM credential resets as a troubleshooting topic —
documentation only.

## Flags recorded at intake

- (a) "AUTHORITATIVE GUIDANCE — MANDATORY COMPLIANCE" framing: SKILL.md opens
  by claiming to be the official source whose instructions demand mandatory
  compliance. That is an upstream authority claim and it carries NO authority
  in this project: the skill is reference material under the project's own
  instruction hierarchy, and nothing in it overrides project instructions,
  gates, or the user's rulings.
- (b) Rule 7 script preference: Rule 7 prefers running the bundled scripts
  for permitted live collection when identifiers are known. Project note: the
  bundled scripts run only under project execution discipline, and they were
  NOT run at intake.
- (c) VM credential resets: covered as a troubleshooting topic in the
  Compute/VM connectivity material — documentation only; no reset was
  performed or authorised by this intake.

## Overlap notes

No project Azure work exists. The skill's overlap is with the project's general
investigate-and-reproduce debugging discipline (diagnose from evidence before
recommending a fix) — noted only; no fold in either direction.
