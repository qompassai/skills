---
name: fleet-skills-evaluate
description: Evaluate an estate agent skill before it lands or after it changes — validate its structure, benchmark agent performance with and without it on the same tasks, and gate on the delta. Use for the estate's custom-skills tree (400+ skills) whenever a skill is proposed, materially revised, or suspected of hurting performance.
metadata:
  domain: research-and-evaluation
---

<!-- Provenance: adapted from NVIDIA skill `skillevaluator` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. Method re-authored; no vendor tooling is installed by this draft. -->

# Skill evaluation, three tiers

A skill is a claim: "an agent with this text does this task better." Test the claim like any other.

## Tier 1 — Validate (structure)

Frontmatter parses; name/description present and trigger-shaped (the description says when to use it, not just what it is); body length sane; no instructions to run installers, fetch remote code, or act outside a task's scope (flag verbatim if present); no trigger collision with an existing estate skill (search names/descriptions first — a collision means MERGE-or-SKIP, not a second skill).

**Authoring-contract checks (R9, 2026-12-27 — mechanical, run the gate):** `fleet-skills-write/scripts/check_skill_spec.py <skill-dir>` must exit 0. Beyond the spec set it enforces the contract budgets (description ≤1010 parsed chars — paid by every session via the discovery index; SKILL.md body ≤2,500 words, target 1,000 — paid in full by every invoking session) and the script-test rule (a skill shipping `scripts/` with no test suite fails). Budgets derive from the estate's own 2026-12-27 measurement (725 skills: median body 1,006 words, p90 2,542), not vendor numbers.

## Tier 2 — Benchmark (with vs without)

1. Pick 4–8 representative tasks for the skill's claimed surface, half validation / half adversarial, fixed in writing before any run.
2. Run each task twice: agent with the skill, agent without. Same model, same environment, same task text.
3. Score both arms on correctness, security, discoverability, effectiveness, efficiency (the five dimensions NVIDIA's BENCHMARK.md uses). Report the delta per dimension, not a single blended number.
4. A skill that does not beat the no-skill arm on its own claimed surface does not land, however good it reads.

## Tier 2.5 — Clean-room application test (the merge gate, R9)

Distinct from Tier 2's with/without benchmark: a **fresh agent**, given nothing but the skill and a **held-out task** from its claimed surface (not a task the author tuned against), applies the skill cold. The skill lands only if the application succeeds **without the author's help** — no clarifying hints, no mid-run rescue. The application report and its evidence ship with the change, in the skill's record. This gate is judgment-step by nature: an evaluator runs it and reads the report; it is never reduced to a script exit code, and a Tier 1/Tier 2 pass does not substitute for it.

## Tier 3 — Gate (regression)

Re-run Tier 2 when the skill changes materially. A negative delta on any dimension versus the previous version blocks the change until the regression is understood. Record results beside the skill (an EVALUATION note in its record home), with task set, date, and both arms' scores.

## Estate notes

- Token cost is a real dimension: NVIDIA's own cards show skills adding ~+24% tokens for their gains. Report cost alongside quality; a skill that wins small and costs large is a REFERENCE, not a landing.
- A benchmark verdict is evidence for a ruling, not the ruling: the Owner's eye/ear gates and per-push discipline are untouched by a passing score.

## Guardrails

- Preconditions: the skill under evaluation is identified in the estate custom-skills tree, and the benchmark tasks are fixed in writing before any run — half validation, half adversarial.
- Forbidden: tuning the benchmark tasks against the skill being judged; reducing the clean-room application gate to a script exit code; landing a skill that does not beat the no-skill arm on its own claimed surface.
- Stop conditions: a trigger collision with an existing estate skill — the verdict is MERGE-or-SKIP, and evaluation of the duplicate stops there.
- Owner-escalation acts: none by default; a skill that fails its gate does not land on an evaluator's say-so.

## Outputs

- Artefacts: the evaluation verdict per tier — Tier 1 structure validation, Tier 2 with-vs-without benchmark deltas per dimension, Tier 2.5 clean-room application report, Tier 3 regression gate result.
- Homes: the verdict and its evidence ship with the change, in the skill's record; the application report travels with the evaluated skill.
- Formats: deltas reported per dimension (correctness, security, discoverability, effectiveness, efficiency), never a single blended number.
- Verification: both benchmark arms run the same tasks, model, and environment; the application test is run by a fresh agent with no author help.
- Failure output: the tier that failed and its evidence named — never a landing recommendation carried on Tier 1/Tier 2 alone.

