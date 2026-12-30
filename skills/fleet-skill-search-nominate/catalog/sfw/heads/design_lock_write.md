---
name: design-lock-write
description: >-
  Direction-before-code for project UI surfaces
  (Slint apps, qompass.ai web, editor surfaces): classify the surface,
  set bounded design parameters, write the surface's DESIGN.md lock
  (token layers, motion allowances, Locked and Rejected sections)
  before implementation, and gate the build against the lock. Use when
  starting a new screen/surface, redesigning one, or when a UI task has
  no declared tokens or direction. Adapted clean-room from the
  ad-design-engine gate pipeline and MAX-DESIGN token-layer method
  (design-skills review, 2026-12-09).
metadata:
  content_label: sfw
---


# Design Lock

## References index

- `references/lock-format.md` — the DESIGN.md section order and what
  each section must carry for Slint and for web surfaces.
- `references/parameters.md` — the bounded parameter sets (variance /
  motion / density) rprojectd as project surface classes with numeric
  ranges, and which existing project gates each range defers to.

Load the body first; open references only when writing or checking a
lock.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/design-lock-write/SKILL.md (~1335 est. tokens)
- references/lock-format.md — 1943 bytes
- references/parameters.md — 1334 bytes
