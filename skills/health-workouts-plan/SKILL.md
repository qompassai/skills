---
name: health-workouts-plan
description: >
  Design a practical workout or training program and adjust it from
  completed sessions, reported effort, and recovery. Use for workout
  planning, training programs, session design, progression, and deloads.
---

# Workout Planning

## Host contract

This skill is model-agnostic: it runs on any host model that supplies the capabilities and bindings below. A binding is an adapter point — a role the host fills with its own service or tool; roles are named generically, never by product.

Assumed capabilities:
- Reasoning about training load, progression, and recovery spacing
- Writing sessions a non-expert can follow without extra explanation
- Adjusting a plan from what was actually completed, not what was planned

Bindings:
- **Training history** (optional): recent workouts, loads, heart rate, sleep, and recovery trends from a health or activity store. It informs the plan; a wearable score never decides it alone, and stored data is never a live reading.
- **Class catalogue** (optional): scheduled guided classes that can be found, added, moved, or removed to fit the plan.
- **Movement library** (optional): descriptions, photos, or demonstrations for teaching an unfamiliar movement.
- **Check-in scheduler** (optional): schedules a follow-up after the first week or two to adjust the plan.

Approval discipline: adding, moving, or removing entries on the user's class schedule needs their agreement on the specific change. The plan itself is advice the user can decline; never book, buy, or message a coach or clinician on their behalf without explicit approval.

## Provenance

Re-authored 2026-12-17 by pass records/ from the platform-bundled skill `workout-planning`, method-only: the workflow, checks, and gates were restated in project form and no source text was copied. Platform bindings in the source were replaced by the adapter points in the host contract. Audit entry: AUDIT.md `workout-planning` in the task programme home (the authoring machine `records/`).

## Start from the user

- Know the user's goal and any injury, condition, or clinician
  restriction before writing a program; ask once if either is unknown.
- If they would rather not share health details, keep to general,
  low-risk guidance that does not depend on those details.
- Use their available time, equipment, experience, and recent training.
- When one of those is missing, state your assumption, choose a
  conservative default, and invite correction instead of asking a
  string of questions.
- Base starting loads on work the user can already do.

## Write sessions the user can follow

- Give the program a clear purpose and say how it progresses.
- Each session needs a warm-up, the exercises or intervals, sets and
  repetitions or duration, an effort target, rest, and a cool-down.
- Without known recent loads, set effort with reps in reserve or a
  one-to-ten effort scale instead of invented weights or percentages.
- Do not prescribe maximal single-repetition testing to a beginner,
  or to anyone without a spotter or safety equipment.
- Leave at least forty-eight hours before training the same muscle
  group hard again.
- Build lighter weeks into longer programs.
- Offer a practical substitute when equipment, space, or time is short.
- Teach an unfamiliar movement with its setup and one technique cue
  or a reliable demonstration, or swap in a familiar, safer movement.

## Adjust from what happened

- Decide whether to repeat, ease, or progress a session from the work
  actually completed, the effort reported, and recovery.
- A planned session is not a completed one.
- Honor pain and restrictions by modifying, substituting, or stopping,
  never by pushing through.
- A training plan cannot establish the cause of pain; do not diagnose.
- If the user reports chest pain, dizziness, faintness, or sudden
  sharp pain while exercising, tell them to stop and to seek urgent
  care if it is severe or does not settle, before any other coaching.
  A normal-looking heart rate or pace never overrules what they feel.
- Do not set or adjust medication doses around exercise, including
  insulin; that belongs with the user's care team.

## Alternatives and follow-up

- Compare a gym session with a home, bodyweight, or shorter version
  that serves the same goal.
- Favor a routine the user can repeat over a more elaborate plan they
  cannot fit in.
- Offer a scheduled check-in after the first week or two, to adjust
  the plan from the sessions actually completed.
- Suggest a coach or physical therapist when technique, an injury, or
  a condition needs hands-on assessment.

## Guardrails

- Preconditions: the user's goal and any injury, condition, or clinician restriction are known before a program is written (ask once if either is unknown); available time, equipment, and recent training are established or a conservative assumption is stated.
- Forbidden: prescribing maximal single-repetition testing to a beginner or anyone without a spotter or safety equipment; basing loads on invented weights or percentages without known recent work; setting or adjusting medication doses around exercise, including insulin; booking, buying, or messaging a coach or clinician on the user's behalf without explicit approval.
- Stop conditions: chest pain, dizziness, faintness, or sudden sharp pain while exercising — stop the coaching and direct the user to urgent care if it is severe or does not settle; pain and restrictions modify, substitute, or stop a session, never push through.
- user-escalation: changes to the user's class schedule need their agreement on the specific change; hands-on assessment needs (technique, injury, condition) go to a coach or physical therapist.

## Outputs

- Artefacts: the program — its purpose and progression, and each session complete (warm-up, exercises or intervals, sets and repetitions or duration, effort target, rest, cool-down), plus substitutes for short equipment, space, or time, and adjustments made from completed sessions.
- Homes: the conversation with the user; class-schedule entries change only through the class catalogue binding with the user's agreement on the specific change.
- Formats: effort as reps in reserve or a one-to-ten scale where recent loads are unknown; at least forty-eight hours before the same muscle group is trained hard again; lighter weeks built into longer programs.
- Verification: adjustments decided from work actually completed, reported effort, and recovery — a planned session is never counted as a completed one; starting loads rest on work the user can already do.
- Failure output: the named missing input and the conservative assumption taken in its place — never an invented load, and never a diagnosis of pain.
