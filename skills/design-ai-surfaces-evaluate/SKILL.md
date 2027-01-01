---
name: design-ai-surfaces-evaluate
description: >-
  Scored, repeatable UX evaluation for estate
  surfaces where an AI acts — rose/phlow agent faces, glass-face,
  qompass.ai AI features, in-game AI dialogue: an eval set of real
  journeys, unitised criteria, score bands tied to ship decisions,
  and rater calibration. Use when an AI surface is approaching
  release, when "the AI feels off" needs to become a number, or when
  comparing two versions of an AI experience. Adapted clean-room from
  the ai-ux-skill-library's RUBRIC eval method (design-skills review,
  2026-12-09).
metadata:
  domain: research-and-evaluation
---

# AI Surface UX Eval

## References index

- `references/rubric.md` — the four dimensions, their criteria, the
  score bands and the weakest-dimension rule, restated for estate
  surfaces.
- `references/eval-set.md` — how an eval set is built (real,
  messy, and adversarial journeys), gold examples, and rater
  calibration/agreement measurement.

Load the body first; open references when running an eval.

## The principle

An eval is a **decision instrument, not a report card**. Every
criterion must change what ships. A criterion whose score can move
40 points without changing any decision is decoration — cut it
before the eval runs, not after it scores badly.

## Workflow

1. **Name the surface and the decision.** Which AI surface, and what
   ship / iterate / rework decision this eval feeds. An eval with no
   named decision does not run.
2. **Build the eval set** (`references/eval-set.md`): real user
   journeys sampled from actual use, including the messy and
   adversarial ones (nonsense input, mid-task correction, refusal
   cases, the user trying to make the AI contradict itself). Where
   a journey uses an OS-provided service, include its platform path:
   Wayland-first on Linux, with file chooser, sharing, or
   notification flows mediated by `xdg-desktop-portal` under
   Hyprland, plus the equivalent Android/Windows adapter journey
   when a cross-build is intended. Gold examples with agreed scores
   are fixed before scoring starts.
3. **Score the four dimensions separately** — Transparency,
   Recoverability, Predictability, Trust (`references/rubric.md`).
   Report all four before any average; the band is set by the
   weakest of Transparency / Recoverability when either is the
   minimum, because users cannot work around those two.
4. **Calibrate the raters.** Human or model raters score the gold
   set first; agreement is measured and recorded. A rater (including
   a model) that cannot reproduce gold scores within the agreed
   tolerance does not score the real set.
5. **Compare to a baseline.** Every number is reported against the
   prior version, a control, or the named alternative. A score with
   no comparison is a vibe with decimals.
6. **State the consequence.** The report ends with the band's action
   (ship / ship with the weakest dimension on the next board /
   iterate / rework) and the specific journeys that drove the
   weakest dimension. Scores are re-run next release; the eval set
   and gold scores are versioned with the surface.

## Estate notes

- Refusal and correction journeys are first-class eval items here:
  an AI surface that refuses well and recovers well outranks one
  that merely answers well.
- Model raters are permitted and expected (the estate's lanes are
  the workforce), which is exactly why step 4 is a gate and not a
  courtesy.
- This eval judges the *experience* of the AI surface. It does not
  replace capability evals, safety gates, or the Owner's ear/eye
  verdicts; where they disagree, the disagreement is reported, not
  averaged away.
- **Platform conformance is a pass/fail eval dimension beside the
  four scored dimensions**, not a fifth RUBRIC score: a journey
  fails it when a declared service bypasses the portal on
  Linux/Wayland, depends on an X11-only path, loses the task across
  a portal cancellation/denial, or changes behaviour materially
  under the Android/Windows adapter. Report failures by journey and
  platform; do not average them into the UX band.

## Quality gates

- Named decision, named surface, versioned eval set.
- Four dimension scores reported separately; band by the rule.
- Rater agreement measured against gold before real scoring.
- Baseline comparison present; consequence stated in ship terms.
- Portal/Wayland conformance reported separately for every journey
  that invokes an OS-provided service, with intended cross-build
  adapters checked or explicitly marked untested.

## Guardrails

- Preconditions: the surface and the ship / iterate / rework decision this eval feeds are named, the eval set and gold scores are fixed, and raters are calibrated against gold before any real scoring.
- Forbidden: scoring with an uncalibrated rater; reporting an average that hides the weakest dimension; keeping a criterion whose score cannot change any decision; averaging away a disagreement with a safety gate or the Owner's verdict instead of reporting it.
- Stop conditions: a rater cannot reproduce gold scores within the agreed tolerance, or a journey's platform path cannot be exercised — that rater or journey is stopped and named, not scored around.
- Owner-escalation acts: the ship decision itself, and any override of the band's action, are the Owner's acts; this skill produces the scored evidence the decision rests on.

## Outputs

- Artefacts: the eval report of record — four dimension scores reported separately, the band set by the weakest-dimension rule, platform conformance per journey, the baseline comparison, and the band's consequence in ship terms.
- Homes: filed with the surface it evaluates; the eval set and gold scores are versioned with the surface.
- Formats: scores per dimension before any average, journeys named for every platform failure, numbers always against the prior version, a control, or the named alternative.
- Verification: rater agreement against gold is measured and recorded before real scoring counts; the weakest dimension's driving journeys are named in the report.
- Failure output: the dimension or journey that could not be scored named as unscored with its reason — never a band claimed over missing evidence.
