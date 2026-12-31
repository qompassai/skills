---
name: dev-csharp-redteam-attack-code
description: >-
  Red-team the owner's own C# code: adversarial testing of ASP.NET
  Core services, .NET libraries, and Unity clients, in C# idiom.
  Covers the per-ecosystem threat model — unsafe deserialization,
  SQL and command injection, auth and session abuse, SSRF, path
  traversal, and Unity-specific surfaces — plus a bounded attack
  harness and evidence discipline. Composes the security-*
  engagement family; authorised own-code work only. Use when
  attacking, fuzzing, or abuse-testing the owner's C# applications.
  Trigger keywords: red team, deserialization, BinaryFormatter,
  injection, session abuse, SSRF, Unity attack surface.
license: MIT
compatibility: Requires the Owner's own C# code (or a target under a named engagement with written scope, governed by security-engagement-govern-run), a scratch instance of the target service for probing, and the .NET SDK pinned by the target repo for the harness and regression projects. Authorised own-code work only.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# C# red team — attack your own flock's fences

One job: find how the owner's own C# code breaks under attack,
before someone else does — and prove each finding with a harness
and evidence, not an opinion. This is adversarial testing of code
the owner owns or is authorised in writing to test, under the
engagement discipline of the `security-*` family
(`security-engagement-govern-run` governs the engagement;
`security-wstg-run-checklist` and `security-asvs-commission-review`
supply checklists; `security-source-first-audit-run` is the
source-first companion). Sheepdog posture: the flock is ours, the
fences are ours to test.

The full per-surface threat table is in
[references/threat-model.md](references/threat-model.md).

## Bounds first

Authorised targets only: the owner's own repositories, services,
and Unity projects, or a named engagement with written scope.
State the scope (repos, hosts, environments) before the first
probe; production data and third-party systems are out of scope
unless the engagement names them. Findings on other people's code
are reported, not exploited. Every probe is bounded: named request
counts, payload sizes, and wall-clock limits, set before the run.

## The C# threat model (summary)

- **Deserialization** — the classic .NET kill chain: `BinaryFormatter`
  (banned outright by Tiger Style), `NetDataContractSerializer`,
  `SoapFormatter`, `LosFormatter`, `ObjectStateFormatter`, JSON with
  type-name handling enabled (`TypeNameHandling != None`), and
  `XmlSerializer` / `DataContractSerializer` over attacker-shaped
  types. Any endpoint or queue that deserializes untrusted bytes is
  probed first.
- **Injection** — string-built SQL reaching EF Core raw SQL or ADO.NET,
  command execution built from strings instead of
  `ProcessStartInfo.ArgumentList`, LDAP and XPath built by
  concatenation, and template/log injection.
- **Auth and session abuse** — JWT validation gaps (algorithm
  confusion, missing issuer/audience/lifetime checks), cookie flags
  (`HttpOnly`, `Secure`, `SameSite`), session fixation and missing
  rotation on privilege change, password-reset token entropy and
  lifetime, and authorisation checks present on the read path but
  missing on the write path (IDOR by route enumeration).
- **Service surface** — SSRF through user-supplied URLs (including
  redirect chains and link-local/metadata addresses), path traversal
  in file endpoints (canonicalisation and containment, Windows and
  Linux separators both), unbounded upload and decompression,
  regex denial of service (missing regex timeouts on untrusted
  input), and verbose error leakage.
- **Unity surface** (own games and clients) — save and profile data
  deserialized without validation, `PlayerPrefs` trusted as state,
  insecure local storage of tokens, RPC/network messages trusted
  without server-side validation, mod/asset loading paths, and the
  localhost bridges a build exposes. Unity project discipline itself
  stays with `dev-csharp-unity-apply-tiger-style`.

## Harness discipline

1. **Reproduce against a scratch instance.** Attacks run against a
   local or scratch deployment of the owner's build (test host via
   `WebApplicationFactory`, a container, a scratch Unity copy) —
   never first against a live service.
2. **One harness per finding class**, written in C# (`dotnet` test
   project or a small console harness) or a named standard tool,
   with payloads checked in as data. The harness states its bounds
   and asserts the *defended* behaviour, so a fixed finding becomes
   a regression test in `dev-csharp-testing-write-tests`' shape.
3. **Evidence per finding**: the exact request/payload, the observed
   response or state change, the code location (file and member),
   and the minimal reproduction. A finding without a reproduction
   is a suspicion and is labelled as one.
4. **Severity from effect, not from class**: demonstrated effect
   (data read, code execution, auth bypass) outranks theoretical
   class membership; say which was shown.

## Fix verification

A finding closes only when the same harness, unmodified, fails
against the fixed build and the defended-behaviour assertion passes
— then the harness case joins the regression suite. Fixes follow
Tiger Style (`dev-csharp-tiger-style-apply-tiger-style`): parameterised queries, argument-list
process launches, regex timeouts, canonicalised contained paths,
safe serializers with type handling off.

## Dynamic tool loading

Default surface: source read access, `dotnet` (build/test of the
target and the harness), and the engagement-family skills. Load
network probing tools only against the named scratch instance;
load the Unity skill only when a Unity target is in scope; load
fuzzing tooling only for a named parser or deserializer target
with its corpus and bounds stated first.

## Gate

- Scope statement recorded before probing; every probe inside it.
- Every reported finding carries payload, observed effect, code
  location, and reproduction — or is labelled a suspicion.
- Fix verification: original harness fails on the fixed build;
  regression case added to the owner's suite.
- `dotnet test` for harness and regression projects observed and
  reported with counts.

## Pitfalls

- **Probing production first** — the scratch instance exists so a
  crash or a data mutation is cheap. Catch: harness discipline
  step 1, no exceptions for "read-only" probes that mutate state.
- **Class without effect** — reporting "possible injection" where
  parameterisation already holds. Catch: demonstrate the effect or
  label it a suspicion.
- **Fixing without the harness** — a patch nobody re-attacked is a
  claim, not a closure. Catch: the unmodified harness is the fix
  gate.
- **Scope drift** — a finding on a neighbouring system becomes a
  probe of it. Catch: report out-of-scope findings; probing waits
  for the engagement to name the target.

## Guardrails

- Preconditions: scope (repos, hosts, environments) is stated and recorded before the first probe, the scratch instance is the probing target, and every probe traces to the per-surface threat model in references/threat-model.md.
- Forbidden: probing any third-party service or any target outside the recorded scope; probing production first, including 'read-only' probes that mutate state; reporting a class without a demonstrated effect as a finding instead of a labelled suspicion; fixing inside the red-team pass, which destroys the before/after evidence.
- Stop conditions: the target drifts outside the recorded scope, ownership or authorisation is unclear, or an effect cannot be reproduced on the unmodified code — the work stops at that boundary and the item is recorded a suspicion, never promoted.
- Owner-escalation acts: extending scope to a neighbouring system a finding touches, and accepting a confirmed finding as a known risk instead of fixing it, are the Owner's acts; confirmed findings are fixed and re-attacked as separate work.

## Outputs

- Artefacts: the engagement evidence set: the recorded scope statement, per-surface findings each carrying payload, observed effect, code location and reproduction (or labelled a suspicion), and the regression case added to the owner's suite per confirmed finding.
- Homes: the engagement record in the calling lane's record home; regression cases committed in the owner's own test suite; the harness in its harness project beside the target solution.
- Formats: a bounded attack harness in C# idiom per surface (deserialization, injection, auth/session, SSRF, path traversal, Unity surfaces); dotnet test for harness and regression projects with counts reported.
- Verification: the Gate: scope recorded before probing with every probe inside it, every finding evidenced or labelled, fix verification by the original harness failing on the fixed build, and dotnet test counts for harness and regression projects observed and reported.
- Failure output: the surface or leg that could not run named with its cause, and suspicions listed as suspicions — never a clean bill stated as 'the code is safe'.
