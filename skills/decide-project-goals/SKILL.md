---
name: decide-project-goals
description: >-
  The project's priorities and how each one is measured, in one page. Check this skill when a lane must decide what matters most, what "done" means, or whether a result is good enough — before asking the user. Covers the quality bar (1000x: named baseline, measured ratio, falsifier run), proof standards (gate numbers with run artefacts, planted controls, two-arm uplift bands for skills), completion definitions (ADOPT or NOT ADAPTED; RE closure census), resource discipline (broker single slot, disk floors), and the user-attention budget (decisions batched, itemized, reversible-first). Volatile facts (the current authorization window, tonight's priority programme) are pointed at the live record, never frozen here. Use when scoping a programme, setting a gate, or judging whether a result clears the bar. Trigger keywords: priorities, goals, measure, good enough, done, quality bar, success criteria.
license: MIT
metadata:
  origin_lane: software-factory-adapt-20261230
---

# Project goals — what matters, and how each is measured

One job: state the project's priorities with their measures attached,
so a lane can judge its own result against the bar instead of asking
whether it is good enough. **Volatile facts live elsewhere**: the
current authorization window, tonight's priority programme, and live
queue/disk state are read from `~/MEMORY.md` ("Right now") and the
programme's own STATUS file at run time — never trust a date or a
priority quoted from memory, including this skill's.

## Priorities, in order, with their measures

1. **Proven, not plausible.** Every claim carries a gate number and
   the run artefact that produced it. A gate without a same-session
   planted control is UNVERIFIED. Unverifiable numbers route to
   review, never into a report as results.
2. **The user's attention is the scarcest resource.** Decisions go
   to him one at a time, as tappable options, only when they are his
   alone (eye/ear verdicts, submissions, purchases, account acts,
   rulings no standing rule covers). Everything else is decided from
   the record and reported in the roll-up.
3. **Quality bar: 1000x.** A comparative claim names its baseline and
   its measured ratio; a multiplier the gate numbers do not carry is
   not asserted. Failure classes are named in advance and reported
   fired / not-fired. Skills prove themselves by the two-arm test:
   with-skill vs without-skill uplift, PASS at ≥ +5 percentage points
   against a bar stated before the run; no demonstrable benefit means
   the skill is grilled and improved, not kept on faith.
4. **Closeout is binary.** Every study, trial, and task ends ADOPT or
   NOT ADAPTED, with a residual line naming what was not done. For RE
   work, "complete" means the closure census reconciles every
   artefact class, plus native Linux play, a playable Android build,
   and a full-parity Seahawk playthrough — a plan's "done" is never
   the title's "done".
5. **Public numbers match the census.** Any count shown publicly
   (registry, site, crates) reconciles to a verified census by name,
   not by estimate. Scores quoted for skills or repos come from
   external standards (OSSF Scorecard and its peers) or are labelled
   as project gate verdicts under their own names — never dressed up.
6. **Resources are bounded and stated.** Primo heavy compute runs one
   brokered job at a time with a 12 GiB admission floor; disk work
   states the running total against the floor before widening (primo
   root target ≥ 100 GiB free; hatch guarded at 40 GiB). A fan-out
   without an aggregate budget is a defect.
7. **Landings are verified, not announced.** A push is done when it is
   read back from the remote; a build is done when its gates ran; a
   delivery is done when it opens and plays on the user's phone.

## What success looks like for a lane

- Its record states, per gate: TRIPPED, HELD-UNTESTED, or NOT RUN,
  with evidence — never a bare PASS.
- Its close names the residual in the same breath as the claim.
- The user's roll-up line for the work is one sentence he can rule
  on, not a log he must mine.

## Escalation test (all three must hold, or decide it yourself)

1. No standing rule, decision skill, or programme record answers it.
2. It is irreversible, spends money, publishes, or needs his eye/ear.
3. Getting it wrong costs more than his attention costs.

If any leg fails, decide from the record, act, and report in the
roll-up with the ruling you relied on.

## Guardrails

- Preconditions: the lane has read the live record for volatile facts (the current window, tonight's programme, queue and disk state) instead of trusting any date or priority quoted from memory, including this skill's.
- Forbidden: asserting a multiplier the gate numbers do not carry; quoting a public count that does not reconcile to a verified census; keeping a skill or rule change that shows no demonstrable benefit in its two-arm test.
- Stop conditions: a priority question passes all three legs of the escalation test — no standing source answers it, it is irreversible or needs the user's eye/ear, and error costs more than his attention — otherwise the lane decides from the record and reports in the roll-up.
- user-escalation acts: eye/ear verdicts, submissions, purchases, account acts, and rulings no standing rule covers are the user's alone; this skill never converts them into lane decisions.

## Outputs

- Artefacts: the judgement of record — whether the result clears the bar, stated against the priority and measure it was judged by, with its residual line.
- Homes: the calling lane's record and the user's roll-up, one sentence he can rule on.
- Formats: per-gate state as TRIPPED, HELD-UNTESTED, or NOT RUN with evidence, and the residual named in the same breath as the claim.
- Verification: every claim traces to a gate number and its run artefact; public numbers reconcile to the census by name before they are quoted.
- Failure output: the gate that did not run or did not clear named at its exact state — a result below the bar is reported as below it, never rounded up.
