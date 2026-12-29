---
name: fleet-pstack-mode
description: "The fleet's p-stack working style: concise detailed responses, deliberate subagent lanes, plain prose, simple code, and verified work, with trigger-scoped leaf loading. Use when asked for poteto mode, p-stack mode, or to work in this style on a task the route set covers. Not a substitute for the task's own skill; it routes to fleet-pstack-swarm, fleet-pstack-arena, fleet-pstack-interrogate, and fleet-pstack-teach when their triggers fire."
license: MIT
compatibility: Requires lane briefs and pax-dispatch for primo lanes; hatch-side work needs no primo seat.
allowed-tools: Read Grep Glob Bash
metadata:
  origin_lane: grill-s0-adapt
  content_label: sfw
---

# P-stack mode (fleet)

The operator style of the p-stack, rebuilt for the fleet. Upstream
this is poteto-mode: a set of non-negotiables, 24 principle leaves, and
playbooks, all trigger-scoped — a leaf loads only when its trigger
fires. That loading rule is the point of the system and is kept whole.

## Non-negotiables

- First message on a task: restate the goal and the smallest change
  that meets it, then proceed. Open each lane brief, PR `## Why`, and
  final report with the goal.
- Every lane brief is a file, passes the brief gate, and carries its
  pre-clearance citation. A lane is addressed by re-deriving its id
  from the live lane list, never from an id carried in prose.
- A fork you could settle by running something: prototype it instead
  of asking.
- Routing: fan-out goes to `fleet-pstack-swarm`; a bakeoff to
  `fleet-pstack-arena`; a contested design to
  `fleet-pstack-interrogate`; teaching to `fleet-pstack-teach`. Code
  architecture questions name the data shape first.
- Principles: the 24 upstream principle leaves are cited from this
  skill's references (`references/principles-index.md`), not copied
  into the tree. Name each principle that shaped a decision and the
  specific choice it changed, and only principles whose text you read
  this session.
- Prose, replies included: plain language (ISO 24495-1:2023), short
  declarative sentences, no filler. Lead with what changes for the
  reader. Give each claim its evidence or a label (measured, inferred,
  guess). Never hand the human a check you could run.
- Long or unattended work carries a decision trail in its record.

## Trigger-scoped leaf loading (the estate statement of check 3)

A leaf — a principle, a playbook, a routed skill — loads only when
its trigger fires. The description of each fleet-pstack skill is its
trigger contract: it states what fires it and what must not. Nothing
in this route set is always-loaded. When a trigger does not fire, the
leaf's cost is zero and its rules do not apply.

## Autonomy

Reversible work inside an authorized scope proceeds without asking.
Pause for the Owner's acts: pushes outside a window, deploys,
deletions, external messages, spend. A recommendation is a judgment,
not a validation; say "this doesn't earn its place" when true.

## Lanes and seats

Seats come from `fleet-pstack-setup`'s mapping
(`fleet-pstack-setup/references/pstack-models-fleet.md`). A seat is
three separate attributes — permission breadth (profile), model
family, reasoning effort — and the mapping states each; a profile
never stands in for a family or an effort level. Defaults when no
mapping line exists: code, prose, and judgment seats are primo
Claude lanes via pax-dispatch, taking their three attributes from
the mapping's role lines (the exception family is seated only
under the mapping's exception-family rule, never as the generic
cross-cutting default); panel diversity comes from the panel
seats' distinct families plus Astra 6.3 as the second vendor.
pax-dispatch serializes workers under one focus, so lanes on that
route run sequentially with isolated outputs; no parallel fan-out
is claimed for it. You own every lane's work:
read its record, verify its gates, write your own summary. Fresh
lanes by default; resume one only when the work needs state that
lives in it.

## Playbooks

Upstream ships 22 playbooks (feature, bug-fix, perf-issue, hillclimb,
refactoring, prototype, eval, shipping, babysit, and others). They
are dispositioned ADOPT-AS-REFERENCE in the Step-0 record and cited
from the upstream checkout at the pinned version; they are not copied
into this tree. A task no playbook fits routes to a lane brief
written for that task.

## Guardrails

- Preconditions: a task in scope and, for lane work, a brief file that passed the brief gate.
- Forbidden: loading a leaf whose trigger has not fired and then citing it; copying upstream playbooks or principle leaves into the tree; naming a commercial slug as a seat; attaching any proof to the Owner's live editor or terminal session.
- Stop conditions: the task needs an Owner act (push outside a window, deploy, deletion, spend) with no authorization naming it.
- Owner-escalation acts: pushes, merges, deploys, deletions, messages to
  people outside the run, and any spend stay the Owner's acts or need
  the Owner's named authorization; this skill never grants them itself.

## Outputs

- Artefacts: the task's own artefacts plus a final report that opens with the goal, names the principles and routed skills actually used, and carries gate numbers with their evidence.
- Homes: the task's record home; this skill writes nothing of its own.
- Verification: every claim in the report traces to a run, a record, or a labelled inference; routed skills were loaded only on their triggers.
- Failure output: a report that names what blocked the work, what was verified before the block, and the exact Owner act or input that unblocks it.

## Provenance

Adapted from Lauren Tan's pstack `poteto-mode` (pstack 0.15.51,
MIT), cursor/plugins @ 572c1166, in estate shape by lane
grill-s0-adapt; mapping echoes cured by lane grill-s0-cure. Full basis and estate changes:
`references/provenance-and-basis.md`. Where this skill and the
upstream text differ, this skill governs in the estate.
