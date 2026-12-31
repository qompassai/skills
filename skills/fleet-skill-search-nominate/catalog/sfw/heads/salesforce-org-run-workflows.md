---
name: salesforce-org-run-workflows
description: >-
  Run Salesforce hands-on work from the terminal with the `sf` CLI against the user's orgs — inventory and target the right org, deploy/retrieve metadata in an SFDX project, run Apex tests, query with SOQL, and move data — the loop used to complete Trailhead hands-on challenges in a Trailhead Playground up to (never past) the graded Check Challenge click. Use when the user asks to "do the hands-on part", "deploy this to the playground", "run the module challenge in the org", "query the org", or is working a Trailhead module with an org-based unit. Companion to dev-apex-tiger-style-apply-tiger-style (the in-editor Apex loop). (An earlier version of this description also named a `salesforce-trailblazer` companion for the module queue; no such skill exists in the project — Trailhead module work is this skill's own scope.)
metadata:
  content_label: sfw
---

# sf org workflows

The terminal half of the user's Salesforce work: everything a Trailhead hands-on
unit asks an org to *do*, done with `sf` instead of clicks — then parked one
step before the graded action, which is always the user's click.

## The boundary (never cross)

- **Playgrounds and dev orgs only.** All deploys, data changes, and test
  runs happen in `trailheadPlayground` or another throwaway org.
- **map-dev is sealed.** It is a production org. No deploys, no writes, no
  challenge checks against it. Read-only `sf org list` / describe-level
  recon at most, and only when the user asks.
- **Graded actions are the user's.** Never click Check Challenge / Verify in
  Trailhead, never submit quiz answers, never complete superbadge units.
  Your deliverable is: org work done and verified org-side, plus a handoff
  note naming the exact remaining click.
- **No account actions.** No signups, attestations, profile or privacy
  changes, no new playground creation unless the user has approved that
  specific step (org provisioning decisions are his — see the status file).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/salesforce-org-run-workflows/SKILL.md (~1693 est. tokens)
