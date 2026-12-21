# Documented basis

Primary sources the SKILL.md rests on, drawn only from the SKILL.md's
own text. The SKILL.md cites no external URL and no external vendor
specification; its basis is internal.

- The companion `tiger-style-rust` skill — the SKILL.md directs the
  reader to read it first; it governs the code the burn-down touches,
  while this skill is the campaign procedure around it.
- `references/lint-policy.md` in this skill — the project starter
  workspace lint policy the §Starter lint policy section points to.
- `references/learnings-format.md` in this skill — the project
  LEARNINGS capture standard (adapted from the rust-ui/ui pattern, per
  that file) that the §Done when section requires campaign lessons to
  be captured in.
- `scripts/clippy_tracker.py` in this skill — the internal tool that
  reduces the full clippy dump to the tracker.
- `templates/LEARNINGS.md` in this skill — the template for the
  captured lessons.
- The Wasm rule's basis as stated in the SKILL.md: learned upstream,
  applying to the Leptos site (a function containing `web_sys`,
  `wasm_bindgen`, DOM, timers, closures, or cfg-gated wasm bodies must
  never be made const under `missing_const_for_fn`).

Internal basis: the SKILL.md's own Non-negotiables, Scan once scan
whole, Fix policy by class, and Done when sections.
