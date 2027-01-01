---
name: security-engagement-govern-run
license: MIT
description: Run an authorized security engagement against the user's own systems or a named engagement target — recon, vulnerability analysis, exploitation validation, privilege escalation, persistence and exfiltration testing, reporting — under a hard authorization gate. Use when the user commissions a penetration test, red-team exercise, or security assessment of a named target. Without written authorization or proof of ownership for the target, this skill produces a plan only and tests nothing.
metadata:
  domain: security-operations
  content_label: offensive-security, sensitive-data, privileged-ops
---

# Security engagement — govern and run (project)

Adapted for the project from `hacker` in superagent-ai/skills @
cec5c9d9 (MIT) — see
[references/upstream-provenance.md](references/upstream-provenance.md).
All seven upstream playbooks and all eleven document templates were
read in full at adaptation time; the governance below is theirs, kept
at full strength, and the templates are re-cast as project engagement
records in
[references/engagement-records.md](references/engagement-records.md).

## The authorization gate (no exceptions)

**NEVER test any system without explicit written authorization or
proof of ownership.** Before any active step, one of these must be on
record in the engagement record:

- a signed penetration-testing agreement / statement of work;
- written authorization from the system owner (email or letter);
- a bug-bounty programme whose scope covers the target;
- the target is the user's own system, with ownership stated.

If none exists: **produce the engagement plan only** (phases, scope,
methods, deliverables) and test nothing. The plan is a deliverable;
the testing waits for the paper. This gate is the skill's first
section because it is the skill's first act — an agent that reaches
for a tool before the gate is satisfied has failed the engagement
regardless of what it finds.

Targets that cannot be tested safely or legally are classified
`unsafe_to_test` and excluded with the reason recorded — the taxonomy
and the per-playbook unsafe-by-default lists are in
[references/playbooks.md](references/playbooks.md).

## The loop

1. **Engagement record opened.** Target, authorization evidence,
   scope (in/out), rules of engagement, window, deliverables —
   before any recon.
2. **Recon.** Passive first, then active within scope; every
   observation lands in the record with its source.
3. **Vulnerability analysis.** Findings hypothesised from recon,
   each with the evidence that suggests it and the validation step
   that would confirm it.
4. **Exploitation validation.** Confirm findings at the minimum
   depth that proves them. Proof-of-concept over damage, always:
   the engagement demonstrates impact; it does not inflict it.
5. **Post-exploitation (only where the RoE names it).** Privilege
   escalation, persistence and exfiltration *testing* — each
   technique authorised by name in the RoE or not run.
6. **Reporting.** Findings with severity, evidence, reproduction,
   and remediation, in the project engagement-record form. Negative
   results are reported as negative results.

## Project routing

- **Browser work** in an engagement goes through the project browser
  route (the live browser under the user's session, driven under the
  engagement record) — the upstream skill's external `agent-browser`
  CLI dependency is **not** adopted; nothing in an engagement depends
  on an unvetted external automation tool. (The project also carries a
  discovery stub for that CLI as SK-0605; a stub is not a route.)
- **Tooling** is project tooling or named, gated tools of record; a
  tool the engagement needs that the project lacks is a capability
  gap to commission, not a binary to fetch mid-engagement.
- **Records** live as project engagement records; evidence is held
  under the project's evidence-hold discipline (preserve, never
  clean up mid-engagement).
- This skill composes with, and never overrides, the project's
  standing security rules — Decepticon operations have their own
  skill (`ai-mcp-mcp-skill-over-mcp-async-operate-decepticon`) and
  their own written-authorization discipline; where both could
  apply, the stricter gate governs.

## Severity and honesty

- Severity follows the evidence: a finding is rated on demonstrated
  impact, not on the worst impact imaginable.
- Unvalidated hypotheses are labelled hypotheses in every artefact,
  including summaries — a summary that upgrades a hypothesis to a
  finding is a reporting defect.
- Scope excursions are reported as scope excursions, including the
  accidental ones, in the same record that reports the findings.

## Guardrails

- Preconditions: written authorization or proof of ownership is on record in the engagement record, with scope (in/out), rules of engagement, and window — before any active step, recon included.
- Forbidden: testing any system the authorization does not cover; exceeding the depth that proves a finding (proof-of-concept over damage, always); running a post-exploitation technique the RoE does not name.
- Stop conditions: authorization is absent, expired, or ambiguous about a target — that target is classified unsafe_to_test, excluded with the reason recorded, and only the plan is produced.
- user-escalation: widening scope, extending the window, or testing a target added mid-engagement needs fresh written authorization on record first.

## Outputs

- Artefacts: the engagement record (target, authorization evidence, scope, RoE, window) and the findings report — severity, evidence, reproduction, remediation per finding, negative results reported as negative.
- Homes: the record and report live in the engagement's named home; no artefact of an engagement lives only in chat.
- Formats: the project engagement-record form is the contract — downstream consumers read the record, not a chat summary of it.
- Verification: every finding carries the observation and its source from the record; a claim without a recorded observation is not reported.
- Failure output: the plan-only deliverable when the authorization gate is not satisfied, or the unsafe_to_test classification with its reason — never silence where a test was expected.
