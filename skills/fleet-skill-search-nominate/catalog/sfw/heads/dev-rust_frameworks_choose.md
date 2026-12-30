---
name: dev-rust-frameworks-choose
description: >-
  Choose the project framework surface for a new Rust build and start it in
  the project shape: a decision table over the 25 code-frameworks skills
  (axum, actix, loco, rocket, poem, warp, salvo; leptos, dioxus, yew,
  sycamore; slint, egui, iced, tauri, relm4, gpui; ratatui; bevy, fyrox,
  macroquad; clap; uniffi; embassy, rtic), selection criteria in stated
  order, the core+surface scaffold gate, and each member's pinned version
  and headless test route. Trigger when starting a new Rust service, app,
  site, tool, game scene, or embedded build; when the request names a job
  but no framework — "build me a service", "I need a small app for this",
  "what should this be written in", "make a tool that…" — or when two
  framework skills both seem to fit and the choice needs criteria, not
  taste.
metadata:
  origin_lane: skills-pilot-b-20261216
  content_label: sfw
  category: code-frameworks
---


# Framework Chooser — which surface for this job

## 1. Plain-English version

The project has one skill per framework surface, all written in the same
core+surface shape. That is a strength once the right one is picked and a
trap before: twenty-five parallel descriptions, most of them containing
the words "web service" or "desktop app", cannot select among themselves.
This skill is the selection. You state the job, walk the decision table
in §3 in the stated order, land on exactly one member skill, and start
the build through that member's own checked procedure. "Done" means the
choice is recorded with the criteria that made it, the scaffold exists in
the project shape, and the member's headless test route runs green.

If the user or the existing code already names the framework, do not use
this chooser — go straight to the member skill. The chooser exists for
the moment before a framework is named.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-frameworks-choose/SKILL.md (~2476 est. tokens)
