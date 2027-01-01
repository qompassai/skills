---
name: health-fitness-track
description: >
  Review activity, sleep, recovery, training, and body measurements over time
  against the user's goals, using comparable data from their devices and apps.
  Use for fitness trends, sleep and recovery patterns, workout history, weight
  and body composition, and explaining changes between periods.
metadata:
  domain: research-and-evaluation
  content_label: sensitive-data
---

# Fitness Tracking

## Host contract

This skill is model-agnostic: it runs on any host model that supplies the capabilities and bindings below. A binding is an adapter point — a role the host fills with its own service or tool; roles are named generically, never by product.

Assumed capabilities:
- Reasoning over time series of activity, sleep, and body measurements
- Comparing periods on consistent units and definitions
- Distinguishing missing data, sync artefacts, and real change

Bindings:
- **Phone health platform** (optional): steps, workouts, sleep, heart rate, and other metrics synced from the user's telephone and the apps that share into it, on either major mobile platform.
- **Connected device service** (optional): weight, body composition, blood pressure, sleep, and workouts from the user's scales, watches, or recovery trackers.
- **User-supplied records** (optional): screenshots, exports, or numbers the user shares when no account is connected.
- **Activity platform account** (optional): recorded runs, rides, training history, or proprietary recovery and strain scores that stay inside their own platform.

Approval discipline: this skill reads and explains. It needs no approval to review data the user has connected or shared. Deleting health records, or sharing health data onward, always needs the user's explicit approval first.

## Provenance

Re-authored 2026-12-17 by pass records/ from the platform-bundled skill `fitness-tracking`, method-only: the workflow, checks, and gates were restated in project form and no source text was copied. Platform bindings in the source were replaced by the adapter points in the host contract. Audit entry: AUDIT.md `fitness-tracking` in the task programme home (the authoring machine `records/`).

## Scope the question

- Use this skill to understand activity, training, sleep, recovery, and body measurements over time. Designing or changing workout sessions, and preparing a clinical summary for a clinician, are separate tasks with their own methods.
- Start from the user's question and a local date range. When they ask about recent trends without dates, use the last seven days.

## Gather comparable data

- Read phone-synced health data, plus any connected device or app service the user relies on.
- Check which days and measurements each source covers before reading, and distinguish when an activity happened from when it was uploaded. Missing days are unknown, not zero.
- Use consistent units and definitions. Active, total, and workout calories measure different things and must not be added together.
- For sleep, separate time in bed from time asleep, and check which date the source assigns to an overnight session.
- When several devices record the same workout, match the records before combining totals.
- Prefer one consistent source with good coverage, and compare sources only when their disagreement could change the answer.
- If the user would rather not connect an app, work from the screenshots, exports, or numbers they share.
- Many wearable apps can share their data into a phone health platform once the user turns that on in the app, which then makes the data readable in one place.

## Explain the pattern

- Compare the period with a useful baseline, and note changes in devices, wear habits, or routine that could explain a difference.
- Look for a sustained trend before drawing a conclusion from one score.
- Relate the findings to the user's goal and how they feel. Device estimates help explain training and recovery, but they do not diagnose anything.
- Training logs and the user's own sense of effort, recovery, and symptoms add context a wearable misses.
- When measurements disagree, check wear time, definitions, and recording conditions. Keep the disagreement visible when there is no sound reason to prefer one reading.

## Handle concerning readings

- When a reading looks implausible or concerning, such as a very high blood pressure, an irregular-rhythm alert, or a sudden jump in resting heart rate, first rule out a sync or wear error.
- Then report what the reading shows, and when it is worth raising with a clinician.
- Symptoms such as chest pain or fainting need urgent care, not a trend review. Say so plainly.

## Privacy discipline

- Keep health history out of reusable skills and files.
- Save only explicit preferences, such as goals or preferred units, where they help later work.

## Guardrails

- Preconditions: the user's question and a date range are scoped first (the last seven days when they ask about recent trends without dates); source coverage is checked before any reading is used.
- Forbidden: treating missing days as zero; adding unlike calorie definitions together; presenting a device estimate as a diagnosis; deleting health records, or sharing health data onward, without the user's explicit approval.
- Stop conditions: a reading that stays implausible or concerning after sync and wear errors are ruled out — stop the trend review and say when it is worth raising with a clinician; symptoms such as chest pain or fainting need urgent care, not a review.
- user-escalation: deletion and onward sharing of health data are the user's explicit acts; clinical judgement belongs to their clinician.

## Outputs

- Artefacts: the trend review — the pattern over the scoped period against a useful baseline, with device, wear, or routine changes that could explain a difference, and disagreements between sources kept visible.
- Homes: the conversation with the user; only explicit preferences (goals, preferred units) are saved where they help later work — health history is kept out of reusable skills and files.
- Formats: consistent units and definitions throughout (active, total, and workout calories never added together); sleep as time asleep, distinguished from time in bed.
- Verification: coverage checked per source before use (missing days named as unknown, never zero), duplicate device records matched before totals are combined, and concerning readings re-checked against sync and wear error before they are reported.
- Failure output: the named gap — the days, source, or definition that could not be established — never a trend built on silently incomplete data.
