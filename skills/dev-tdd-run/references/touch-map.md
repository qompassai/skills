# Touch map — dev-tdd-run

Language-general test-driven development discipline (red → green at pre-agreed seams, project 50/50 validation/adversarial split, boundary-only mocking). It is guidance that runs the target project's own test suite; it names no server, binary, or service of its own.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - undetermined: no test binary is named — the runner is the target project's own (cargo test, pytest, the project's test command, etc.), chosen per project and not fixed by the bundle
paths_read:
  - the target project's source and test files in its working tree (machine: hatch or primo — whichever hosts the project)
paths_written:
  - the target project's test files, written first (failing) and its source files, changed to green, in the same working tree
processes_services:
  - none — no daemon or service; test runs are one-shot processes of the project's own runner
sibling_skills:
  - dev-rust-tdd-drive-development (SK-0202) — the Rust-specific TDD skill, which governs its scope per this skill's own description
  - fleet-engineering-apply-workflows (SK-0247) — carries the same TDD-at-seams discipline in its workflow set
external_services:
  - none — no external service is contacted

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill-card.md, references/mocking-at-boundaries.md, references/test-examples.md, references/upstream-provenance.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-04)
