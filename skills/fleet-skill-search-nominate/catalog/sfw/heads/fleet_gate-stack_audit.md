---
name: fleet-gate-stack-audit
description: "Prevent the registration-without-gates defect class: a member's job/finetune track registering outputs that were hashed but never artefact-scanned, with serving eligibility written as a constant or not computed at all, zero-gate jobs registering as eligible or bare, and a FAIL behavioural verdict registering with only a prose warning. Carries the four-leg audit procedure for censusing ANY member's registration paths against the Adapter gate stack, and the gate_stack_conformance Rust battery (named cases, fail-first proof obligation) that members adopt into their own suites. Use when auditing a member that registers artefacts, when a member gains a NEW track, or when accepting a registration-path change."
metadata:
  content_label: sfw
---


# Gate-Stack Conformance

## Purpose

One job: make the Adapter gate stack (AGENTS.md) *checked*, not just
stated, at every registration path in the fleet. The law says an
adapter the project makes passes four legs before it is served —
(1) the intake artefact gates run over the adapter itself,
(2) a base-digest pin, (3) a pre-registered behavioural battery whose
absence reads as UNGATED, (4) a derived card. Legs 1–3 live or die at
one place in each member: the code path that writes a registry entry.
This skill is how that path gets audited, and the battery that keeps
it audited.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/fleet-gate-stack-audit/SKILL.md (~2580 est. tokens)
- skill.yaml — 753 bytes
