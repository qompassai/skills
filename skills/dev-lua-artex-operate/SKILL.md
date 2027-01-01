---
name: dev-lua-artex-operate
description: >-
  Operate ARTEX (BaaRai continuation, AGPL-3.0), the self-hosted
  autonomous penetration-testing platform: dual-graph planner/worker
  loop, sandboxed workers, recording proxy evidence model,
  interception and scope gates, budgets and noise governor. Own
  systems and written authorization only. Use when planning or
  running an ARTEX engagement. Trigger keywords: ARTEX, autonomous
  pentest, planner worker graph, evidence-backed findings.
compatibility: >
  Requires a self-hosted ARTEX install (BaaRai continuation, AGPL-3.0): the Go monolith with embedded UI and PostgreSQL as its only external dependency for the single-binary route, and the sandboxed worker runner available (ARTEX refuses or pauses without it — no silent local fallback). Runs only against systems the operator owns or holds written authorization to test, scope gate configured before the first task.

metadata:
  origin_lane: lua-skills-set-20261218
  domain: security-operations
  content_label: offensive-security, privileged-ops
---

# ARTEX operations — autonomous pentesting, evidence-bound

**Authorization scope: ARTEX runs only against systems you own or
hold written authorization to test, with the platform's scope gate
configured before the first task. Its own README restricts use to
authorised testing; the AGPL-3.0 licence additionally means a
modified version offered over a network must offer its complete
corresponding source.**

## What it is

ARTEX (github.com/baarai/artex — the continuation of Autumn-27/
ARTEX, whose original repo is no longer public) is a self-hosted,
model-agnostic autonomous pentest platform: a Go monolith (single
binary, Next.js UI embedded) with PostgreSQL as its only external
dependency for the single-binary route. It is not a chat wrapper
around a scanner: a planner decomposes a goal into intents,
workers execute them with real tools, and results write back into
two linked graphs. (Star/fork counts on the repo page are
extraordinarily high for its age — report them as rendered, never
as verified popularity.)

## The operating model to learn

- **Dual graph.** The *asset graph* is shared across tasks
  (root domain → subdomain → IP/service → app/endpoint; agents
  submit raw observations, the program computes ownership and
  dedup). The *exploration graph* is per task (goal / intent /
  fact / finding / hint). Anchors join them and power
  test-coverage reporting.
- **Event-driven loop.** Any graph change wakes the planner; the
  planner reads graph overview, coverage, and scope, and dispatches
  0..N intents (most wake-ups dispatch 0). A worker claims exactly
  one intent, executes it (Kali/Bash/HTTP through the recording
  proxy), and writes back assets, facts, findings, and a per-step
  activity record. The planner keeps a durable per-task todolist
  for ordered multi-step chains. A task closes when `prove_goal`
  succeeds. A separate **retester** role re-tests findings:
  still reproducible / fixed / cannot confirm.
- **Roles**: planner, worker, mainagent (human-in-the-loop chat),
  goals (decomposition and scope extraction), retester.

## The evidence model — the part worth copying everywhere

- A **recording MITM proxy** traces every tool call's HTTP; a
  finding is verified only when bound to captured request/response
  evidence with verbatim quotes (checked after gzip/deflate
  decoding), plus a proof-of-exploitation level and verification
  note. Findings without bound evidence do not verify.
- A browser extension can capture authenticated sessions into the
  same traffic store (bodies truncated, binaries skipped).
- This model — claim + captured traffic + verbatim quote + an
  independent retest — is the estate's standard for any
  agent-produced finding, ARTEX or not.

## Controls you configure before running

- **Sandbox (default-required)**: agent shell/tools run in
  disposable per-task worker containers spawned by the runner; if
  the runner is unavailable, ARTEX refuses or pauses — there is
  no silent local fallback. `ARTEX_SANDBOX=off` is a loud, logged,
  dev-only opt-out; never use it on an engagement.
- **Scope/target gate**: on by default when a task carries
  company/asset rules. Know its limit, stated in its own README:
  the gate governs the targets a tool call *declares*; it is not
  a control on a sandboxed worker's raw sockets — egress control
  is the separate per-task egress proxy's job. Configure both.
- **Interception gate**: any tool call can require human approval;
  rules match by string, regex, or **argv-prefix** (exact
  simple-command prefix; pipes, redirections, subshells, and
  wrappers deliberately do not match — write rules knowing that).
  Every approval records who or what decided: human, rule, model,
  system, or turbo.
- **Turbo mode** auto-approves per task — except deny-rule matches
  and persistent changes to custom tools, MCP servers, and skills,
  which still wait for a human. Know that list before enabling it.
- **Budgets and noise**: token/turn budgets per task and per
  intent force wrap-up; the noise governor sets per-host
  rate/burst/jitter and scanner pacing (quiet / balanced /
  aggressive). For testing your own production-adjacent systems,
  start at quiet.
- **Untrusted-output boundary**: tool output is nonce-framed as
  data, not instructions. Leave it on; disabling it
  (`ARTEX_UNTRUSTED_BOUNDARY=0`) removes the prompt-injection
  guard on everything the target sends back.
- **Platform hygiene**: secrets are AES-256-GCM at rest and the
  platform refuses to start if encrypted data exists without a
  usable key; the UI binds loopback by default; first-run setup is
  claimed with a one-time token from the logs. Treat the runner
  token and LLM keys as engagement credentials.

## Bundled skills and extension

ARTEX ships its own skill directories (recon, API security, code
audit, nuclei, Ghidra, patch-diff, an EDR-bypass research skill,
and more) and extends via MCP servers and custom tools. Review a
bundled skill's content before an engagement the way you would
review any third-party tool: it will execute with the worker's
reach. The optional Ghidra sidecar exposes decompile/string/
attack-surface tools to workers.

## Defence cross-reference

Running ARTEX against your own systems doubles as a detection
exercise: its traffic is proxy-shaped, paced by the noise
governor, and graph-driven. `dev-lua-autonomous-agent-defend`
covers what this looks like from the defender's chair and how to
tell your authorized run from someone else's.

## Companions

- `ai-mcp-mcp-skill-over-mcp-async-operate-decepticon` — the other autonomous
  platform in this set; compare governance models before choosing.
- `dev-lua-autonomous-agent-defend` — the defence pair.
- `dev-lua-pentest-script-engagements` — manual Lua testing methodology
  and engagement discipline.

## Guardrails

- Preconditions: written authorization for the target systems is held, the scope/target gate and the per-task egress proxy are configured before the first task, budgets and the noise governor are set (quiet first for production-adjacent systems), and the interception rules are written knowing argv-prefix matching does not match pipes, redirections, subshells or wrappers.
- Forbidden: running with the sandbox off on an engagement (ARTEX_SANDBOX=off is a loud, logged, dev-only opt-out); disabling the untrusted-output boundary (ARTEX_UNTRUSTED_BOUNDARY=0); enabling turbo mode without knowing its still-human list (deny-rule matches and persistent changes to custom tools, MCP servers and skills); verifying a finding that is not bound to captured request/response evidence with verbatim quotes.
- Stop conditions: the runner is unavailable — ARTEX refuses or pauses and the engagement stops there rather than falling back locally; the platform refuses to start over encrypted data without a usable key; a finding's evidence does not verify after decoding — the finding is reported unverified, not shipped.
- Owner-escalation acts: authorizing an engagement against any system, enabling turbo mode on an engagement, and accepting an unverified finding into a report are the Owner's acts; this skill operates the platform inside the gates and names failures.

## Outputs

- Artefacts: the engagement record — the dual-graph state (asset graph and task graph), the findings each bound to recording-proxy evidence (captured request/response, verbatim quotes, proof-of-exploitation level, verification note), the approval log (who or what decided each intercepted call: human, rule, model, system, or turbo), and the budget/noise settings the run used.
- Homes: the ARTEX platform's own stores (graphs, traffic store, approval log); the engagement report in the home the calling brief names.
- Formats: findings in the platform's evidence-bound form; the report drawn from the graphs and traffic store, never from worker narration alone.
- Verification: each finding re-checked against its captured traffic after gzip/deflate decoding, with its proof-of-exploitation level and verification note present; the approval log complete for every intercepted call.
- Failure output: the unverified finding or missing approval record named — never an engagement reported on worker narration without bound evidence.
