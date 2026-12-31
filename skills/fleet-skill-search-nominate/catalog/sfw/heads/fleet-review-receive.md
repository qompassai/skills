---
name: fleet-review-receive
description: >-
  Receive code review feedback — a Pax gate verdict on lane work, reviewer
  comments on a pull request (upstream projects, NUR, F-Droid/fdroiddata),
  or the user's corrections — without implementing any of it blind.
  Verify each finding against the code or artefact before acting, clarify
  everything unclear up front, push back with evidence when a finding is
  wrong, and answer reviewers factually: what was checked, what changed,
  what was verified. Use whenever review feedback, a gate verdict, or
  reviewer comments land on work in this project.
license: MIT
metadata:
  content_label: sfw
---


# Receiving Code Review

## Purpose

One job: make review reception a verification act, not a social one.
Feedback is a set of claims about the code. Each claim gets checked
against the artefact before it is acted on; what survives checking gets
implemented one item at a time; what the evidence contradicts gets
answered with the evidence.

This binds to the project's existing discipline rather than replacing
any of it: investigate-and-reproduce first (a finding is reproduced or
read against the code before it informs a change), the verifier clause
(a fix is claimed only with the check that proves it), and rule 13 (a
correction lands in the record that carried the original claim).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/fleet-review-receive/SKILL.md (~2210 est. tokens)
