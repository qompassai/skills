---
name: decide-empirical-research
description: >-
  How the project tests an idea before building it: the evidence ladder a lane climbs before any claim, port, or fix is believed. Covers reproduce-first bug discipline, planted controls and sentinel pairs (a clean result without its control is UNVERIFIED), falsifier runs named in advance, the two-arm comparison for skills and rules, the grill eval for anything non-free (reverse-engineer the mechanism, rebuild natively, never dispose on price alone), decompile-before-ruling for compiled artefacts, MEASURE-FIRST for port and rewrite verdicts, twin-run byte-identity for determinism claims, and read-back verification for landings. Ends with the capability-gap rule: a missing tool is a commission, not a blocker. Use when evaluating an idea, a tool, a claim, or a bug report — before building. Trigger keywords: test the idea, evaluate, should we build, evidence, reproduce, trial, research.
license: MIT
metadata:
  origin_lane: software-factory-adapt-20261230
---

# Empirical research — test it before you build it

One job: the order of operations that turns an idea into evidence.
No claim, port, purchase-substitute, or fix is believed until it has
climbed the rung that matches its kind. When a rung cannot be run,
the result is recorded HELD-UNTESTED with the reason — never smoothed
into a pass.

## The ladder, by claim kind

- **A bug**: investigate and reproduce first. The confirmed cause,
  reproduced, precedes any fix recommendation; a report states the
  reproduction and the cause before any cure. No cure from symptoms.
- **A gate or check**: it ships with a positive control the verifier
  must catch (a planted error, a known-bad input) in the same
  session, plus a verifier-owned sentinel pair — one check built to
  pass, one built to fail. Either sentinel behaving wrong invalidates
  the run. Countable things are counted mechanically against ground
  truth, never by the lane's own tally.
- **A comparative claim** ("faster", "better", "1000x"): named
  baseline, measured ratio, falsifier run reported, failure classes
  named in advance as fired / not-fired. No control arm, no claim.
- **A skill or a rule change**: the two-arm comparison — same tasks,
  same model, with vs without, bar stated before the run (skills:
  PASS at ≥ +5 pp uplift). Blind grading: the grader did not execute
  and does not know the authorship. Keep only what wins; no
  difference means delete the change.
- **Anything non-free**: the grill eval — what does it do
  mechanically, and what rebuilds natively on the project stack? A
  non-free item is never disposed of on price alone, and the paid
  route itself stays barred by no-spend; the RE-derived native build
  is the substitute.
- **A compiled artefact**: decompile before ruling. Nothing is
  "unreadable" or "nothing to adapt" until a recovery attempt with
  the best available tooling has run and its completeness is stated
  (managed .NET → ILSpy-class; native → Ghidra-class census).
- **A port or rewrite verdict**: MEASURE-FIRST. Evidence-strict, or
  the verdict waits for the measurement.
- **A determinism claim**: twin-run byte-identity on the same inputs,
  or it is not deterministic yet.
- **A landing**: read back from the remote (ls-remote), re-run the
  gates on the landed tree, verify the artefact opens/plays. A claim
  the measurement contradicts is corrected in the record that carried
  it.

## The capability-gap rule

Where the project lacks the capability a test needs, building that
capability is part of the work — a missing tool is a commission,
never a blocker verdict. The gap is named in the record that surfaces
it, with a disposition: built, building, or a named residual with its
reason.

## Stopping rules

- A 429 or a provider block is a hard stop for that scope in this
  attempt; report partial progress, do not route around it.
- A measurement that contradicts a claim corrects the claim, in the
  record that carried it, the same day.
- "Unmeasurable" is a finding, stated plainly with the instrument
  that would measure it — never a licence to estimate.

## Guardrails

- Preconditions: the claim kind is named before its rung is chosen, and the falsifier and failure classes are named in advance of the run.
- Forbidden: a fix recommended from symptoms without a reproduced cause; a comparative claim without a control arm; disposing of a non-free item on price alone; ruling a compiled artefact unreadable before a decompilation attempt.
- Stop conditions: a sentinel behaves wrong, a provider returns 429 or a block, or the rung cannot be run — the run stops for that scope and the result is recorded HELD-UNTESTED with the reason.
- user-escalation acts: adopting the tested item, spending, and any verdict the evidence cannot carry are the user's acts; this skill orders the evidence, it does not rule past it.

## Outputs

- Artefacts: the evidence of record — the reproduction, the gate run with its controls, the measured ratio against its named baseline, and the verdict the evidence carries.
- Homes: the calling lane's record, with run artefacts filed beside it; claims corrected in the record that carried them.
- Formats: gate numbers with their run artefacts cited, ratios against a named baseline, failure classes reported fired or not-fired.
- Verification: a clean result carries its same-session positive control; countable results are counted mechanically against ground truth, never by the lane's own tally.
- Failure output: the rung that could not run named as HELD-UNTESTED with its reason — never smoothed into a pass, and an unmeasurable aspect stated as UNMEASURED.
