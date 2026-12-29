---
name: fleet-pstack-interrogate
description: "Adversarial multi-seat review of a change or design: adversaries try to break it, and only findings proven by a run survive. Use for 'interrogate', 'adversarial review', 'challenge this', 'stress test this', 'find blind spots', or 'tear this apart'. Not for fixing; findings are reported, fixes are a separate act. Not for a bakeoff between candidate solutions; that is fleet-pstack-arena."
license: MIT
compatibility: Requires seatable adversary lanes with their own worktrees and a runnable target (tests, a repro route, or a prototype route for designs).
allowed-tools: Read Grep Glob Bash Write
metadata:
  origin_lane: grill-s0-adapt
  content_label: sfw
---

# Interrogate

Adversaries try to break a change or a design. A finding survives
only when a run proves it. Report the findings. Do not apply fixes.

## Frame

The scope is what the user names. Otherwise it is the branch diff
from its merge base with the base branch, through the working tree.
State the intent in your own words, from the user's message, the
commits, and the PR description. Ask the user when the intent is
unclear.

## Fan out

Run arena Phase A steps 3–4 and Phase B, with four changes. Read the
`interrogate reviewers` line of the fleet mapping in place of
`arena runners`. The reviewers run sequentially on the pax-dispatch
route (it serializes workers under one focus), each with its own
isolated output; the two Claude reviewer seats are distinguished
by family, per the mapping, where family diversity is the intent.
Copy the scope's uncommitted changes into each
worktree. Give each adversary the scope, the intent, and this brief:

> Break this change. Prove each finding with a run against the real
> code, such as a failing test, a repro script, or command output
> that shows the wrong behavior. For a design or plan, run a
> prototype or probe the current tree. Keep repros in your own
> worktree. Report each finding with a title, the exact command, the
> output it printed, and the output the intent requires. Leave out
> anything you did not run. That covers style, naming, structure, and
> risks that need a future change to matter. No findings is a valid
> result.

## Verify

Verify each finding per arena Phase F by rerunning its command.
Keep a finding when the output shows the failure and the failure
breaks the intent. Drop the rest. Merge findings that share a root
cause. Adversaries find different failures, so the verdict keeps
every verified finding, not one adversary's list.

## Trigger-scoped loading

Loads only on an interrogation trigger: an adversarial-review ask, or
a change the caller names as contested.

## Guardrails

- Preconditions: a named scope and a statable intent; where the intent is unclear, the user's clarification comes first.
- Forbidden: applying fixes (report only); keeping a finding no run proved; counting style, naming, or future-risk observations as findings.
- Stop conditions: no adversary can be seated, or the scope cannot be run or probed at all — report the block; an unrun interrogation produces no findings section.
- Owner-escalation acts: pushes, merges, deploys, deletions, messages to
  people outside the run, and any spend stay the Owner's acts or need
  the Owner's named authorization; this skill never grants them itself.

## Outputs

- Artefacts: Intent (the restatement); Findings (per verified finding: the command, its output, how it breaks the intent, and which adversaries found it — or 'no verified findings'); Dropped (per adversary, the count dropped and why).
- Homes: the caller's record; repros stay in each adversary's own worktree and are cited by path.
- Verification: every kept finding was re-proven by rerunning its command in the verify phase; the rerun output is the evidence.
- Failure output: a report naming why no finding could be verified (unseatable adversaries, unrunnable scope) — never an empty findings list presented as a clean pass.

## Provenance

Adapted from Lauren Tan's pstack `interrogate` (pstack 0.15.51,
MIT), cursor/plugins @ 572c1166, in estate shape by lane
grill-s0-adapt; mapping echoes cured by lane grill-s0-cure. Full basis and estate changes:
`references/provenance-and-basis.md`. Where this skill and the
upstream text differ, this skill governs in the estate.
