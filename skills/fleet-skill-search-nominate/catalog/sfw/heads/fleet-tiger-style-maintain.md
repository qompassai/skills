---
name: fleet-tiger-style-maintain
description: "Maintain the fleet's 73 dev-*_tiger-style_* guides with a recurring audit loop: a driver gathers each guide, live upstream/toolchain probes, and landed-practice evidence from AGENTS.md/MEMORY.md/TOOLS.md, then a capable LOCAL model served by rose on primo ONLY (rose-only serving rule — no cloud models, no llama-server, no external model APIs) reviews it. Mechanical drift (stale review dates, superseded validation evidence, dead tool names) is caught by the driver's checks and corrected with before/after listed; substantive doctrine changes are proposals for the user, never self-applied. Use when auditing, refreshing, or expanding a tiger-style guide, when a language/tool releases a new version, or when a tranche record must state whether the model step ran. The model step is a single named call site (rose_review) in the driver; if rose is unreachable the step is recorded NOT RUN with its cause — a model run is never fabricated."
metadata:
  content_label: sfw
---


# Tiger Style Guide Maintenance

## Purpose

Keep the 73 `dev-*_tiger-style_*` guides true against two moving
targets: upstream language/tool releases, and the project's own
landed practice (rulings in AGENTS.md / MEMORY.md / TOOLS.md and the
day's records). Drift is **caught and corrected**, not just
documented: the driver runs mechanical drift checks, the reference
artefacts a guide carries are re-validated on the live toolchain,
and mechanical corrections land with before/after listed in the
run's REVIEW.md. Anything that changes doctrine is a proposal for
the user.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/fleet-tiger-style-maintain/SKILL.md (~1454 est. tokens)
