# Playbooks — distilled (project)

Distilled from the seven upstream playbooks in superagent-ai/skills
@ cec5c9d9 (`hacker` skill references, MIT), all read in full at
adaptation time (2026-12-19). The governance language — authorization
gate, `unsafe_to_test` taxonomy, unsafe-by-default lists — is kept at
the upstream's strength; technique detail is summarised to the
decision-relevant essentials. The full upstream texts remain of
record in the staging copy (hatch
`~/workspace/skill-batch4-20261219/sources/hacker/`).

## Shared structure (every playbook)

Each playbook opens with the same governance spine: authorization
required before testing; a list of target classes that are
unsafe-by-default for that playbook's techniques; planning-only mode
when authorization is absent. That uniformity is deliberate and is
preserved here: **no playbook in this family proceeds on a weaker
gate than any other.**

## The seven playbooks

- **Reconnaissance.** Passive sources before active probing; scope
  confirmation is part of recon, not a preliminary to it — anything
  discovered outside scope is recorded and left alone.
- **Web application.** Injection, authentication, session, access
  control classes; validation at proof depth (a marker, a controlled
  record), never at data-destruction depth.
- **API.** The web playbook's classes plus API-specific surfaces
  (object-level authorization, mass assignment, rate limits);
  production APIs are unsafe-by-default for load-shaped tests.
- **Network / infrastructure.** Enumeration discipline, segmentation
  checks; safety systems and production control networks are
  unsafe-by-default, full stop.
- **Privilege escalation.** Post-access only, and only where the RoE
  names it; the goal is demonstrating the path, not entrenching.
- **Persistence & exfiltration testing.** RoE-named techniques only;
  exfiltration is proven with canary data created for the engagement,
  never with real data — a proof that moves real data is an incident,
  not a finding.
- **Reporting.** Severity from demonstrated impact; evidence and
  reproduction for every finding; remediation stated at the cause.

## unsafe_to_test (taxonomy, kept)

A target or technique is classified `unsafe_to_test` — excluded,
reason recorded — when testing it would risk safety systems,
production availability outside the agreed window, third-party data
or systems outside scope, or legal exposure the authorization does
not cover. The classification is made before the test, by the
engagement lead, and is not overridable by a finding's potential
value.
