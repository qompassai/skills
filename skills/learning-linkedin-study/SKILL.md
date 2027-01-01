---
name: learning-linkedin-study
description: >-
  Pick LinkedIn Learning courses for a stated goal and turn a chosen
  course into study notes: shortlist at most three candidate courses
  from the LinkedIn Learning catalogue by syllabus fit, level, and
  recency, convert the chosen course's syllabus and material into
  mechanism-level notes files with worked exercises, and track
  progress across sessions in a durable local tracker file. Use when
  the user asks to learn X with LinkedIn Learning, wants a course
  found on a topic, wants notes made from a course they are taking,
  or wants to resume a LinkedIn Learning track. Pairs with goal and
  certification workflows (e.g. Salesforce cert prep).
metadata:
  domain: teaching-and-learning
---


# Muse + LinkedIn Learning

LinkedIn Learning supplies the lectures; Muse supplies everything around
them that makes lectures stick: selection against a goal, notes that
teach the mechanism, drills that expose gaps, and a memory of where the
study left off. This skill is a workflow authored for the user — it describes
a way of working, not an integration LinkedIn offers.

## The four phases

### 1. Goal → shortlist

1. State the goal as an outcome, not a topic: "pass Platform Developer I"
   or "be able to review a JWT implementation", not "learn security".
2. Find candidates: search LinkedIn Learning's public catalog pages (web
   search / the user browsing their signed-in catalog). For each
   candidate capture: title, author, duration, level, syllabus
   (chapter list), and last-updated date if shown.
3. Cut to a shortlist of at most three, ranked by: syllabus overlap with
   the goal, level fit (skip intro material he can already test out of),
   and recency for fast-moving topics. Present the tradeoff in one line
   each; the user picks. Enrollment is the user's click.

### 2. Course → study notes

Work one course section at a time, from material actually available:
the syllabus, the user's notes, or transcripts/exercise files the user
provides in-session. For each section produce a notes file that:

- opens in plain language, then goes to mechanism depth (the house
  style — never label it "ELI5"),
- uses collapsible `<details>`/`<summary>` sections so the file stays
  scannable (standing markdown rule),
- ends with "exam/job gotchas": the distinctions the material is really
  testing,
- links claims back to the course section they came from.

Store notes under `~/workspace/learning/<track>/<course-slug>.md` unless
the track already has a home (e.g. Salesforce study material lives with
the Salesforce program files).

### 3. Notes → drills

From each notes file, generate drills in three forms, hardest last:

- **Flashcards** — term → mechanism, not term → definition.
- **Self-quiz** — multiple-choice or short-answer with an answer key
  kept in a collapsed section so the file is usable without Muse.
- **Worked exercise** — a small task in the real tool (a SOQL query to
  write, a code snippet to review, a config to sketch) with a model
  answer, again collapsed.

When the user answers drills in chat, grade against the mechanism,
name the exact misconception when wrong, and log the weak spots in the
tracker — they become the next session's warm-up.

### 4. Progress tracking

One tracker per track: `~/workspace/learning/<track>/TRACKER.md`.

| Course | Section | Notes | Drills | Weak spots | Next |
|---|---|---|---|---|---|

Update it at the end of every study session, and read it at the start
of the next one — resuming means "last session you finished X, weak on
Y, next is Z", stated before any new work. Streaks and percentages are
the user's business inside LinkedIn Learning; this tracker records
*understanding*, not playback.

## Boundaries

- No LinkedIn login, enrollment, or playback automation — the user's
  browser, the user's account actions.
- No credential requests, ever; no video downloads; work only from
  material the user can legitimately share in-session.
- Don't invent course contents: if a syllabus or transcript isn't
  available, say the notes for that section are blocked on it and offer
  the shortlist-phase material instead.
- Certifications and graded assessments stay the user's — drills are
  practice, never a substitute submission.
## Available connectors

Use `muse.connector_search` to find the current connector docs before following
recovered instructions.

## Outputs

- Artefacts: a shortlist of at most three candidate courses (title, author, duration, level, syllabus, last-updated date, one-line tradeoff each); per-section study notes files with worked exercises and exam/job gotchas; drills in the three forms (flashcards, self-quiz with collapsed answer key, worked exercise with collapsed model answer); the per-track tracker, updated at the end of every session.
- Homes: notes under ~/workspace/learning/<track>/<course-slug>.md and the tracker at ~/workspace/learning/<track>/TRACKER.md, unless the track already has a home.
- Formats: notes open in plain language, then go to mechanism depth, with collapsible details/summary sections and claims linked back to the course section they came from.
- Verification: resuming reads the tracker first and states the position (last section, weak spots, next) before new work; weak spots from graded drills are logged in the tracker as the next session's warm-up.
- Failure output: the named block — a section whose syllabus or transcript is not available is reported blocked on it, never filled with invented course contents.
