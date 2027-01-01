---
name: grill-me
description: A relentless interview to sharpen a plan or design.
disable-model-invocation: true
metadata:
  domain: research-and-evaluation
---

Call the Skill tool with "grilling".

## Guardrails

- Preconditions: the user has invoked this interview themselves (this skill is user-invoked only — the `disable-model-invocation` field is its trigger contract, and it stands); the `grilling` skill it delegates to is available.
- Forbidden: firing on the model's own judgement; acting on the plan or design being sharpened; substituting a summary of the plan for the interview itself.
- Stop conditions: the delegate is unavailable, or the user ends the interview — stop and say so; do not improvise the interview inline.
- Owner-escalation: every decision in the tree is the user's; nothing is settled by the agent's recommendation alone.

## Outputs

- Artefacts: the sharpened plan or design — the decision tree worked to an empty frontier, with each decision settled by the user's answer.
- Homes: the conversation in which the user invoked the interview; this stub writes no files of its own.
- Formats: the delegate's round format — numbered frontier questions, each with a recommended answer the user can accept with "yes".
- Verification: the frontier is empty and the user confirms a shared understanding before anything is acted on.
- Failure output: a named unfinished tree (the branches still open) — never a plan presented as settled.
