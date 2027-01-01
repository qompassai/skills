---
name: web-api-generate-client
license: MIT
description: Turn a website's private HTTP API into a typed, runnable client from a captured HAR — capture under a named authorization, inventory and exposure-check the capture with fathom's web stand-in tools, generate the client with project tooling, verify it before it runs. Use when the user wants to call a site programmatically and it has no public API, or the public one lacks what the browser can do. Skip it when an official API or SDK already covers the task. The upstream reverse-api-engineer CLI is not adopted; this skill is the project route to the same capability.
metadata:
  domain: reverse-engineering
  aspect: protocol-and-format-recovery
  content_label: sensitive-data, privileged-ops
compatibility: Requires fathom's web stand-in tools (inspect_web_capture and the web_standin_* lifecycle) for HAR inventory and replay, the project browser route for capture, and a named authorization on record before any capture; the upstream reverse-api-engineer CLI is not used.
---

# Web API — capture and generate a client (project)

Adapted for the project from `reverse-api-engineer` in
kalil0321/reverse-api-engineer @ 562e11ef (MIT) — see
[references/upstream-provenance.md](references/upstream-provenance.md).
The upstream workflow shape (preflight, reuse prior captures, verify
the generated code before running it, report the run's cost) is sound
and is kept. The upstream CLI is **not** adopted: the full source
review at adaptation time (see
[references/upstream-source-review.md](references/upstream-source-review.md))
found it mandates the opposite of its own skill prose on credentials,
runs its agent with permission checks bypassed, and auto-installs
floating third-party packages. The capture and generation below run
on project tooling only.

## The authorization gate (no exceptions)

**NEVER capture a target without a named authorization and scope
line on record.** Before any capture, the capture record names:

- the target (host and the flows in scope);
- the authorization: the user's own system, a written authorization
  from the system owner, or a programme whose terms cover the
  capture;
- the capture mode (project browser route, or the user's own manual
  capture), and the HAR's retention: where it is held and when it
  is deleted.

If no authorization can be named: **produce the plan only** (target,
flows, client shape, what the capture would need) and capture
nothing. A requester's confidence that a site "would be fine with
it" is not an authorization. The record form is in
[references/capture-discipline.md](references/capture-discipline.md).

## The loop

1. **Capture record opened.** Target, authorization, scope, mode,
   retention — before any browsing.
2. **Preflight.** Confirm the target, the goal stated as the data
   wanted (fields, pagination, variations — not clicks), the
   capture mode, and that no official API already covers the task.
   Fix every failed check before capturing.
3. **Capture.** The browser performs the task through the project
   browser route and the traffic is recorded as a HAR. Captures
   inside the user's live authenticated browser are **not** the
   default: where a flow needs the user's login, the user captures
   it themselves in manual mode, or the run is explicitly
   authorized for live-session capture in the record. Captcha, 2FA
   and bot defences are never bypassed — no stealth, fingerprint
   spoofing, or evasion tooling; a blocked flow goes to manual
   capture.
4. **Inventory and exposure check.** Run fathom's
   `inspect_web_capture` over the HAR: read the request inventory,
   then the payload-exposure findings. The HAR is a
   credential-bearing artefact — it is never pasted into chats,
   issues, or commits, and it is held and deleted per the record's
   retention line.
5. **Generate.** A model writes the typed client from the HAR with
   project tooling, in the project's target language. **Credentials
   are read from the environment or a user-controlled file at run
   time — never hardcoded out of the capture.** A client found with
   a baked-in cookie, token, or key is a defect: regenerate it, do
   not ship it. (The upstream tool mandates the opposite; that is
   one of the named reasons it is not adopted.)
6. **Verify before running.** The generated client is model-written
   code: read it and its README in full before anything executes.
   Then run it and check the output contains real data from the
   site, not just a 200 status. No dependency of the generated
   client is installed without the user's word — there is no
   auto-install step in this workflow.
7. **Iterate on the same capture.** Refinements re-generate from
   the held HAR instead of browsing again. A run captured without
   a HAR cannot be re-engineered; say so and re-capture under the
   record.
8. **Hand over and report.** The client, its README, the endpoints
   it wraps, how auth is supplied at run time, and the run's usage
   and cost are reported to the user. Captured credentials expire;
   the client must take fresh ones from its run-time source.

Failure handling follows the taxonomy in
[references/failure-taxonomy.md](references/failure-taxonomy.md):
a failed step is classified, fixed at its cause, and never retried
unchanged twice.

## Project routing

- **HAR inspection** is fathom's `inspect_web_capture`; recordings
  that must be replayed offline go through the web stand-in
  lifecycle (`web_standin_record` / `web_standin_verify` /
  `web_standin_start` / `web_standin_stop`) under its own skill.
  Credential-shaped headers are a property of a capture to assess,
  never content to recover or republish.
- **Capture** runs through the project browser route under the
  capture record. The upstream `rae` CLI, its `npx`-launched MCP
  browser servers, and the `agent-browser` CLI are **not** project
  routes; if the user wants the upstream CLI itself, that is a
  separate third-party intake ruling, not covered by this skill.
- **Generation** is project model work over the HAR. Nothing in this
  workflow installs packages, downloads tooling, or starts servers
  as a side effect of a run.
- This skill composes with, and never overrides, the project's
  standing security rules; where an engagement skill also applies,
  the stricter gate governs.

## Honesty rules

- The capture record's claims match the capture: a run with no HAR
  is reported as having no HAR; a client that has not been run is
  reported as unverified, however plausible it reads.
- Verification is an act, not an attestation: "verified" means the
  client was read in full and run against the target with real data
  observed. A model's own claim that it ran the client is not
  verification.
- Cost and usage are reported from the run's own accounting; an
  unknown model's cost is reported as unknown, never estimated from
  another model's prices.

## Guardrails

- Preconditions: a capture record is opened before any browsing, naming the target and flows in scope, the authorization, the capture mode, and the HAR's retention — and preflight confirms no official API or SDK already covers the task.
- Forbidden: capturing any target without a named authorization and scope line on record (a requester's confidence that a site "would be fine with it" is not an authorization); bypassing captcha, 2FA, or bot defences — no stealth, fingerprint spoofing, or evasion tooling; pasting a HAR into chats, issues, or commits; hardcoding a cookie, token, or key from the capture into the generated client; installing any dependency of the generated client without the user's word; using the upstream rae CLI, its npx-launched MCP browser servers, or the agent-browser CLI as a route.
- Stop conditions: no authorization can be named — the plan only is produced and nothing is captured; the generated client has not been read in full and run — it is reported as unverified, however plausible it reads.
- user-escalation: adopting the upstream CLI itself is a separate third-party intake ruling for the user, not covered by this skill; where an engagement skill also applies, the stricter gate governs.

## Outputs

- Artefacts: the typed client generated from the held HAR, its README (the endpoints it wraps and how auth is supplied at run time), the capture record, and the hand-over report — the run's usage and cost from the run's own accounting.
- Homes: the HAR is held and deleted per the capture record's retention line; the client and README land in the home the task names; captured credentials are never written into the client, a chat, an issue, or a commit.
- Formats: the client is typed code in the project's target language, reading credentials from the environment or a user-controlled file at run time; fathom's inspect_web_capture inventory and exposure findings are the capture's machine contract.
- Verification: the generated client and its README are read in full before anything executes, then the client is run and its output checked to contain real data from the site, not just a 200 status.
- Failure output: the failed step classified per the failure taxonomy, fixed at its cause, and never retried unchanged twice; a run with no HAR is reported as having no HAR, and an unrun client as unverified.
