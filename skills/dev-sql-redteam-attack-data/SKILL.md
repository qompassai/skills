---
name: dev-sql-redteam-attack-data
description: >-
  Adversarially test the user's own PostgreSQL databases: injection paths through app layers, privilege escalation between roles, row-security bypass, and dangerous-function surfaces, under authorised bounds with strict evidence discipline. Use when red-teaming an project database or app data layer, auditing a grant matrix or RLS policies, or probing SECURITY DEFINER and search_path surfaces. Trigger keywords: red team, injection, privilege escalation, row security, RLS bypass, SECURITY DEFINER, search_path, grant audit.
license: MIT
compatibility: >-
  Requires PostgreSQL on Linux and an engagement brief naming the user's own target, roles, permitted probe classes and stop conditions; probes run only against that named target, on throwaway copies where they write or escalate.
metadata:
  origin_lane: language-skills-programme-20261229
---

# SQL red team — attack your own data layer

One job: adversarially test the user's own databases the way an
attacker who reached the application would — and produce evidence
strong enough to fix from. Sheepdog posture: attack your own
flock's fences. This skill composes the engagement family
(`security-engagement-govern-run`, `security-wstg-run-checklist`,
`security-redteam-hackerone-run` for method and reporting shape)
and the SQL standard (`dev-sql-tiger-style-apply-tiger-style`);
it does not replace either.

## Authorised bounds — before any probe

- Targets are the user's own databases and applications, named
  in the engagement brief, on scratch, staging, or — only where
  the brief says so in words — production-shaped copies. No
  third-party database, ever, under any reading of a brief.
- Every probe runs as a named role, against a named target, in a
  recorded session. Probes that write, escalate, or exfiltrate
  run on throwaway copies; on a live target the brief names the
  permitted probe classes and the stop conditions.
- Stop conditions bind absolutely: unexpected access to real
  personal or credential data ends the probe; the finding is
  recorded from the minimum evidence that proves it (a row
  count, a column name, one masked row) — never a data haul.

## Threat model — the surfaces, in the order attackers use them

1. **Injection through the app layer.** Every place application
   code builds SQL: string concatenation, format-string query
   builders, dynamic `ORDER BY` / identifier interpolation,
   second-order injection (stored values later concatenated),
   and PL/pgSQL functions that build dynamic SQL internally.
   Probe classes: error-based, boolean-blind, time-based, and
   UNION extraction — each against a canary table whose rows
   prove reach without touching real data.
2. **Privilege escalation between roles.** The application role
   reaching DDL, table ownership powers, or another role's
   rights: unexpected memberships, `SET ROLE` paths, grants
   inherited through PUBLIC, owner-equivalence through function
   ownership, and default privileges that quietly widen a new
   table's audience.
3. **Row-security bypass.** Policies that look present but do
   not bind: `BYPASSRLS` attributes, policies missing for one
   command (a policy for SELECT but not UPDATE), owner-forced
   exemptions, views that run as their owner and leak across
   tenants, and `security_barrier` absent where a view filters
   sensitive rows.
4. **Dangerous-function surfaces.** `SECURITY DEFINER` functions
   without a pinned `search_path` (hijack via a shadowed object),
   unpinned `search_path` on any privileged role, extension
   functions reachable by low roles, server-side file and
   program surfaces (`COPY ... TO PROGRAM`, file-read functions)
   that must be superuser-only, and untrusted-language functions
   creatable by non-superusers.

A fuller per-surface probe table lives in
[references/threat-model.md](references/threat-model.md).

## Procedure

1. **Recon from the catalog, as each role.** For every role in
   scope, record its attributes, memberships, effective grants,
   `search_path`, and the policies and definers it can reach.
   The catalog diff against the intended grant matrix is the
   first finding set — most escalation paths are visible here
   before any live probe.
2. **Probe one surface at a time.** Each probe states its
   hypothesis (the fence and the expected failure), runs the
   minimum test that decides it, and records the exact statement,
   the role, and the database's exact response. A write that
   fails for an unrelated reason is not evidence a wall exists;
   a read that succeeds against the canary is proof, not a hint.
3. **Chain only on evidence.** Escalation chains are built from
   proven steps only — each link is a recorded probe result,
   never a plausible guess. An unproven link is reported as a
   hypothesis, labelled as such.
4. **Report for fixing.** Every finding names the surface, the
   role, the deciding probe, the observed response, and the cure
   in the build skill's terms (grant change, policy fix, pinned
   `search_path`, parameterized query). Findings without a
   deciding probe are observations, not findings.

## Evidence discipline

- The session transcript (statements, roles, responses) is the
  evidence; summaries cite it, never replace it.
- Minimum proof: canary rows, counts, and catalog rows over real
  data. Real personal or credential data is never copied into a
  report; its reachability is the finding.
- Negative results are recorded with the probe that produced
  them — a fence that held is a result, and the probe is what
  makes it one.
- Gate numbers or it didn't happen: probes run, surfaces
  covered, findings by class — counted from the transcript.

Dynamic loading: the default surface is psql plus the catalog
queries. The engagement family loads when the brief needs formal
scoping or reporting; `data-postgresql-provision-read-role`
loads when a finding's cure is a reader-role rebuild; the
build skill loads when handing cures to the data-layer owner.

## Gate

- Recon catalog dump recorded for every in-scope role, diffed
  against the intended grant matrix.
- Every surface in the threat model either probed (transcript
  cited) or named as not probed, with the reason.
- Findings each carry a deciding probe; stop conditions were
  honoured, and any stop is recorded with its trigger.
- Cures are stated in build terms and re-probed after the fix:
  the same probe, now failing the right way, closes the finding.

## Pitfalls

- **Probing an unnamed target** — if the brief does not name it,
  it is out of scope, however reachable it looks.
- **Evidence by haul** — dumping a table to prove reach destroys
  trust and data-handling discipline; the canary and the count
  prove the same point.
- **A plausible chain reported as proven** — label hypotheses;
  only probed links are findings.
- **Fixing mid-engagement without re-probing** — a cure is a
  claim until the original probe fails the right way against it.

## Outputs

- Artefact: the findings report: each finding carries its deciding probe (statement, role, exact response) and a cure in build terms, with unprobed surfaces named with their reasons, landed in the engagement record the brief names.
- Verification: the recon catalog diff against the intended grant matrix and the probe transcript behind each finding; a finding with no deciding probe is reported as a suspicion, never as a break, and proof is minimum evidence (a count, a column name, one masked row), never a data haul.
- Failure output: the failing gate's log excerpt and the named pitfall or failure-catalogue entry it matches, reported before any retry.
