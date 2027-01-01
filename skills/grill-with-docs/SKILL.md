---
name: grill-with-docs
description: A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go.
disable-model-invocation: true
metadata:
  domain: research-and-evaluation
---

Call the Skill tool twice, for "grilling" and "domain-modeling".

## Guardrails

- Preconditions: the user has invoked this interview themselves (this skill is user-invoked only — the `disable-model-invocation` field is its trigger contract, and it stands); both delegates it calls, `grilling` and `domain-modeling`, are available.
- Forbidden: firing on the model's own judgement; acting on the plan or design being sharpened; writing ADRs or glossary entries for decisions the user has not actually settled in the interview.
- Stop conditions: either delegate is unavailable, or the user ends the interview — stop and say so; docs record only what was settled up to that point.
- Owner-escalation: every decision in the tree is the user's; a document records their ruling, never the agent's recommendation alone.

## Outputs

- Artefacts: the sharpened plan or design (the decision tree worked to an empty frontier) plus the documents created as the interview settles decisions — ADRs and glossary entries in the domain-modeling delegate's forms.
- Homes: the project's own documentation homes, as the domain-modeling delegate names them; nothing is documented for a decision the user has not settled.
- Formats: the delegate's round format for the interview; ADR and glossary entries in the project's existing forms.
- Verification: the frontier is empty, the user confirms a shared understanding, and each document traces to a decision settled in the interview.
- Failure output: a named unfinished tree and the documents not written for its open branches — never a document presenting an unsettled decision as made.
