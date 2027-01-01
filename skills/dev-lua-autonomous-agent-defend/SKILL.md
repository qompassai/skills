---
name: dev-lua-autonomous-agent-defend
description: >-
  Defend against autonomous offensive agents (ARTEX, Decepticon,
  and the class they define): recognise agent-shaped traffic and
  cadence, govern your own authorized runs so they are attributable
  and distinguishable, require evidence-bound findings, and
  convert findings into verified fixes. Use when hardening the
  sites you oversee or reviewing an autonomous test run. Trigger
  keywords: autonomous agent detection, agent traffic, pentest
  governance, finding verification, retest.
metadata:
  origin_lane: lua-skills-set-20261218
  domain: infrastructure
---

# Defence — autonomous offensive agents on your network

The defence pair for `dev-lua-artex-operate` and
`ai-mcp-mcp-skill-over-mcp-async-operate-decepticon`. Autonomous pentest platforms
are dual-use in the strongest sense: you will run them against
your own systems, and the same platforms are available to anyone
else. Defence therefore has two halves — **govern your own runs
so they are unmistakably yours, and detect the class when it is
not yours.**

## Govern your own runs (attribution is a control)

- Every authorized run has, before it starts: a written scope and
  Rules of Engagement, named operator, named window, named source
  infrastructure (the sandbox egress addresses), and the
  platform's own gates configured — ARTEX's scope gate **and**
  egress proxy (they are separate controls; the scope gate governs
  declared targets, not raw sockets), Decepticon's read-only RoE.
- Announce the run to whoever watches your telemetry, with the
  egress addresses and the expected tool mix. An authorized run
  that surprises your own monitoring has failed its governance
  even if every finding is real.
- Keep the platforms' approval trails: ARTEX records who or what
  approved each gated call (human / rule / model / system /
  turbo); Decepticon's findings live in workspace artefacts and
  its knowledge graph. Those records are the difference between
  "our test" and "an incident" during any later review.

## Detect the class (when it is not yours)

Agent-driven testing has a shape human testing doesn't:

- **Cadence and coverage**: systematic, graph-driven enumeration
  — assets revisited in dependency order, few idle gaps, tool
  calls at machine regularity, pacing that looks like a rate
  governor (because it is one: per-host rate/burst/jitter
  profiles, low-and-slow scanner flags, automatic 429/503
  backoff).
- **Proxy-shaped traffic**: requests funnelled through a single
  recording/egress point; uniform headers and TLS traits across
  otherwise unrelated tool behaviours.
- **Spawned infrastructure**: short-lived containers or hosts
  appearing for a single phase (a C2 server, a BloodHound
  instance, a headless browser), then disappearing.
- **Interactive-tool cadence**: msfconsole/sliver-class tools
  driven through persistent terminal sessions with
  prompt-detection timing — bursts of commands at inhuman
  regularity inside one long session.
- **LLM-shaped egress**: the platform's model calls leave the
  sandbox's management network toward LLM providers — on a
  network segment with no sanctioned agent platform, that egress
  is the same high-value signal as in
  `dev-lua-ai-agent-defend-against-malware`.

None of these alone is proof; together, from infrastructure that
is not on your authorized-run register, they are an incident.

## Findings discipline — demand evidence, then retest

- Accept a finding (from your own run or a third party's) only in
  the evidence-bound form ARTEX teaches: the claim, the captured
  request/response, the verbatim evidence quote, a severity/
  proof level, and a verification note. An agent's prose summary
  is not evidence.
- Close the loop with an independent **retest**: after the fix,
  the same technique is re-run and the verdict recorded — still
  reproducible / fixed / cannot confirm. A finding closed without
  retest is a hope. (Decepticon's planned attack → defend → verify
  loop is this discipline; it is roadmap for them and standing
  practice here.)
- Track coverage, not just findings: both platforms can report
  what was actually tested (asset graph, anchors, OPPLAN
  completion). "No findings" from a run that covered a third of
  the estate is a coverage finding, not a clean bill.

## Hardening the environment agents exploit

- The platforms chain ordinary weaknesses: enumeration that
  works because services announce themselves, credentials that
  work across systems, lateral movement that works because the
  network is flat. The fixes are the unglamorous ones — service
  minimisation, unique credentials, segmentation between sites,
  egress control — verified by the next authorized run.
- Protect the test infrastructure itself: an autonomous
  platform's management plane holds scopes, credentials, LLM
  keys, and a graph of everything it found. It is a high-value
  target; patch it, bind it to loopback or a management network,
  and treat its tokens as engagement credentials.

## Companions

- `dev-lua-artex-operate`, `ai-mcp-mcp-skill-over-mcp-async-operate-decepticon`
  — the offensive pairs.
- `dev-lua-ai-agent-defend-against-malware` — egress and host-hunting
  discipline shared with the single-agent pattern.
- `security-asvs-commission-review` — the review standard findings feed into.

## Guardrails

- Preconditions: the systems hardened or reviewed are the reader's own or under their oversight, and every run reviewed was itself authorized and attributable — scope, credentials and tasking named before its findings are weighed.
- Forbidden: closing a finding without the retest the Findings discipline requires; treating scan coverage as a clean bill (coverage is not absence); running or reviewing an autonomous test against a third party without written authorization; leaving the test platform's own management plane unhardened while hardening its targets.
- Stop conditions: a finding's evidence does not bind to captured artefacts, or the retest does not reproduce the fix — the finding stays open and is reported open; a run cannot be attributed (no scope, owner, or credential record) — its traffic is treated as the hostile class until attribution is established.
- Owner-escalation acts: authorizing an autonomous run against any system, accepting a residual finding as a known limitation, and exposing the platform's management plane beyond loopback or a management network are the Owner's acts; this skill governs and verifies inside the gates.

## Outputs

- Artefacts: the defence account — the attribution record for the reader's own authorized runs (scope, credentials, cadence, distinguishing marks), the agent-class detection notes for runs that are not theirs, the evidence-bound finding list with retest results, and the hardening changes the findings drove (service minimisation, unique credentials, segmentation, egress control).
- Homes: the finding and hardening records in the homes the calling brief names; run attribution records with the run's own evidence.
- Formats: findings in the evidence-bound form the skill requires (claim + captured evidence + retest result); hardening changes as named configuration or code diffs in the target tree.
- Verification: every closed finding carries its retest result; every hardening item is verified by the next authorized run or a named check; coverage is reported as coverage, never as a clean bill.
- Failure output: the finding left open named with the missing evidence or failed retest — never a review that reports closure the retest did not earn.
