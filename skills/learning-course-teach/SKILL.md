---
name: learning-course-teach
license: MIT
description: Teach the user a topic as a multi-session course of study, project style — hardest problem first, a plain-language opening followed by full mechanism depth with no depth rationed, lessons grounded in primary sources actually opened, and progress held in the project goals system. Use when the user asks to learn a topic as a course of study, not a one-off question. The deliverable is taught lessons over sessions; no card decks or study apps are operated. Named learning-course-teach to sit distinctly beside learning-codebase-teach, which teaches a single codebase.
metadata:
  domain: teaching-and-learning
---

# Teach — a course of study (project)

Adapted for the project from `teach` in mattpocock/skills @ 6634aff3
(MIT) — see
[references/upstream-provenance.md](references/upstream-provenance.md).
The name is this build's recorded choice: upstream ships two skills
both called `teach` (Matt Pocock's and backnotprop/pstack's); the
project names them by function — this one `learning-course-teach`
(a course on a topic), its sibling `learning-codebase-teach`
(understanding one codebase).

## The project inversions (read first — they reverse upstream defaults)

1. **Hardest problem first.** The user learns by tackling the
   hardest problems head-on. Sequence lessons toward the real,
   hard problem the mission names — do not spend sessions on
   preliminary toy versions of it. The zone of proximal development
   is used to *sequence* the attack, never as a ceiling that rations
   depth or defers the real thing.
2. **Plain opening, full depth, same lesson.** Every lesson opens in
   plain language that opens the door, then gives the real mechanism
   at full depth. Never dumb down the substance; simplify the
   explanation. A lesson that stays shallow "for now" is a failed
   lesson.
3. **State lives in the project systems.** The mission is a goal
   (project goals system); what has been learned, and what was
   corrected, is memory (project memory system). Upstream's cwd state
   files (MISSION.md, learning-records/, NOTES.md) are **not**
   created — a course that strands its state in a working directory
   loses it at the next session.
4. **Delivery in project forms.** Lessons are delivered as the
   conversation and, when the user wants a durable artefact, as a
   document through the project document route. Upstream's assumed
   self-contained HTML lesson files and auto-open behaviour are not
   the delivery contract.

## What is kept, at full strength

- **Mission first.** Every lesson ties to the reason the user is
  learning this. If the mission is unclear, questioning the user
  about it is the first lesson's real work. Missions change as skill
  grows; update the goal and record the change in memory.
- **Primary sources, actually opened.** Knowledge is gathered from
  high-quality, high-trust resources; claims are cited to sources
  opened in the session, never to parametric memory dressed as
  research. Before resources are gathered, gathering them is the
  focus.
- **Storage strength over fluency.** Fluency (in-the-moment
  retrieval) gives an illusory sense of mastery; the goal is
  long-term retention. Build it with retrieval practice (recall from
  memory), spacing (practice distributed over time) and interleaving
  (mixed related topics, for skills practice).
- **Feedback loops.** Skills are taught through practice with the
  tightest feedback loop available — ideally immediate and automatic.
  Quiz construction discipline from upstream is kept whole: answers
  of equal length, correct-answer position varied, no formatting
  clues.
- **Knowledge before skill, difficulty placed correctly.** For
  acquiring knowledge, difficulty is the enemy (it eats the working
  memory needed for understanding); for acquiring skill, difficulty
  is the tool (effortful retrieval builds storage strength).
- **Wisdom delegates to community.** Questions that need real-world
  testing are answered as far as knowledge goes, then pointed at a
  community where the skill is practised for real — unless the user
  has said they do not want that, which is respected.
- **Reference essence.** Each course accumulates compressed
  reference material (glossaries above all) in the project's durable
  homes; once a glossary exists, its terms are used consistently in
  every lesson. Jargon is defined in the same breath it is used.

## Lesson shape

One lesson teaches one tightly-scoped thing tied to the mission and
gives a single tangible win — at the hardest level the mission
supports, per inversion 1. It names its primary source, practices
the skill with feedback, and ends by inviting the follow-up questions
that are the real continuation. What was learned — especially
non-obvious insights and corrections of earlier lessons — is written
to memory the same session; a correction strikes and supersedes the
earlier record rather than silently replacing it.

## Guardrails

- Preconditions: the mission is established (or questioned until it is) before lessons are sequenced, and knowledge for a lesson comes from primary sources actually opened in the session.
- Forbidden: creating upstream's cwd state files (MISSION.md, learning-records/, NOTES.md) — course state lives in the project goals and memory systems; rationing depth or deferring the real problem behind toy preliminaries; citing parametric memory as if it were research.
- Stop conditions: the mission is unclear and the user has not settled it — the first lesson's work is the questioning, not content delivery.
- user-escalation: none in the ordinary run — mission changes are the user's, proposed in the lesson and recorded in memory when he makes them.

## Outputs

- Artefacts: the taught lessons themselves — each opening in plain language, then the full mechanism depth, tied to the mission, naming its primary source, with practice and feedback built in; durable artefacts only when the user wants them, through the project document route.
- Homes: the conversation; course state lives in the project goals system (the mission) and the project memory system (what was learned and corrected) — never in cwd state files.
- Formats: one tightly-scoped lesson per session beat, ending by inviting the follow-up questions that continue the course.
- Verification: every claim is cited to a source opened in the session; a correction strikes and supersedes the earlier memory record rather than silently replacing it.
- Failure output: the named gap — an unclear mission taken to the user as the first lesson's work, or a claim that could not be grounded in an opened source, stated as ungrounded.
