---
name: game-production-studio-execute-story
description: Execute one ready studio story end to end. Seats the role named in the story, works only inside that role's domain grant, runs validation (tests, build) before any review gate, and for visual stories captures run-and-observe evidence from the launched game before handoff. Use when the user says "dev this story", "work story <id>", or when running the production loop on a story whose story-ready verdict is on record. Do NOT use on a story that has not passed story-ready (route it to game-production-studio-create-stories or game-production-studio-gate-check), and do not close the story here — closure is game-production-studio-close-story.
metadata:
  content_label: sfw
---


# Studio Dev Story — execute one story

## Purpose

Do exactly the work the story names, with the right role seated,
inside its domain, validated before it is reviewed. The story file is
the brief; this skill's discipline is refusing everything the brief
did not authorize.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-production-studio-execute-story/SKILL.md (~1375 est. tokens)
