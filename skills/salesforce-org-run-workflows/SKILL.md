---
name: salesforce-org-run-workflows
description: >-
  Run Salesforce hands-on work from the terminal with the `sf` CLI against the user's orgs — inventory and target the right org, deploy/retrieve metadata in an SFDX project, run Apex tests, query with SOQL, and move data — the loop used to complete Trailhead hands-on challenges in a Trailhead Playground up to (never past) the graded Check Challenge click. Use when the user asks to "do the hands-on part", "deploy this to the playground", "run the module challenge in the org", "query the org", or is working a Trailhead module with an org-based unit. Companion to dev-apex-tiger-style-apply-tiger-style (the in-editor Apex loop). (An earlier version of this description also named a `salesforce-trailblazer` companion for the module queue; no such skill exists in the project — Trailhead module work is this skill's own scope.)
compatibility: Requires the sf CLI with at least one connected throwaway org (trailheadPlayground or another dev/playground org); re-authentication is a browser login and an user act, and the sealed production org map-dev is never a deploy or write target.
metadata:
  domain: business-ops
  content_label: sensitive-data, privileged-ops
---
# sf org workflows

The terminal half of the user's Salesforce work: everything a Trailhead hands-on
unit asks an org to *do*, done with `sf` instead of clicks — then parked one
step before the graded action, which is always the user's click.

## The boundary (never cross)

- **Playgrounds and dev orgs only.** All deploys, data changes, and test
  runs happen in `trailheadPlayground` or another throwaway org.
- **The production org is sealed.** No deploys, no writes, no
  challenge checks against it. Read-only `sf org list` / describe-level
  recon at most, and only when the user asks.
- **Graded actions are the user's.** Never click Check Challenge / Verify in
  Trailhead, never submit quiz answers, never complete superbadge units.
  Your deliverable is: org work done and verified org-side, plus a handoff
  note naming the exact remaining click.
- **No account actions.** No signups, attestations, profile or privacy
  changes, no new playground creation unless the user has approved that
  specific step (org provisioning decisions are his — see the status file).

## Step 0 — Inventory before touching anything

```bash
sf org list                 # aliases, usernames, connection status
sf config get target-org    # what a bare command would hit
```

Confirm the target org alias *in the command* (`-o trailheadPlayground`)
rather than relying on the default whenever more than one org is connected.
If the org you need is not Connected, stop: re-auth is a browser login,
which is the user's step. Report the exact blocker; do not attempt credential
workarounds, and never ask for credentials.

## The hands-on loop (per module unit)

1. **Read the unit's requirements literally.** Note every object, field,
   value, name, and picklist value it demands — challenge checkers match
   strings exactly, including API names and capitalization.
2. **Build in a project.** Work inside an SFDX project
   (`sfdx-project.json` at the root; scaffold with
   `sf template generate project -n <name>` only if none exists.
   The older `sf project generate` form is deprecated — live help on
   sf 2.159.7 says: "The `project generate` command has been deprecated.
   Use `template generate project` instead.").
3. **Author metadata as files**, not Setup clicks: custom objects/fields as
   `*.object-meta.xml` / `*.field-meta.xml`, Apex as `.cls` + `-meta.xml`,
   flows as `.flow-meta.xml`. Files are reviewable, diffable, redeployable.
4. **Deploy to the playground:**
   `sf project deploy start -o trailheadPlayground -d force-app`
   (narrow `-d` to the changed paths for iteration speed).
5. **Verify org-side** — never trust a successful deploy alone:
   - Data/schema: `sf data query -o trailheadPlayground -q "SELECT ..."`
     (SOQL reference below).
   - Logic: `sf apex run test -o trailheadPlayground -n <TestClass> -r human`
     or anonymous Apex for a quick probe:
     `sf apex run -o trailheadPlayground -f scripts/apex/probe.apex`.
6. **Record and park.** Update the module status file
   (the module status file): what was
   deployed, the verification evidence, and the exact remaining click for
   the user ("Trailhead → <module> → <unit> → Check Challenge").

## SOQL from the terminal

```bash
sf data query -o trailheadPlayground \
  -q "SELECT Id, Name FROM Account WHERE Industry = 'Technology' LIMIT 10"
sf data query -o trailheadPlayground -t -q "SELECT Id FROM Contact"  # Tooling API
sf data query -o trailheadPlayground -q "..." -r csv > out.csv       # bulk-friendly output
```

- Quote the whole query; escape for the shell once, not per-clause.
- For schema discovery use `sf org list metadata` / `sf sobject describe`
  equivalents via `sf data query -t` on EntityDefinition when unsure of an
  API name — a wrong API name is the #1 cause of "the challenge checker
  can't find it" failures.
- SOQL *inside* Apex (embedded queries, completion) is dev-apex-tiger-style-apply-tiger-style's topic;
  this skill covers SOQL as an org-verification tool.

## Data moves (when a unit needs records)

```bash
sf data import tree -o trailheadPlayground -f data/accounts.json
sf data export tree -o trailheadPlayground -q "SELECT Id, Name FROM Account" -d data/out
sf data delete bulk -o trailheadPlayground -f data/delete.csv -s Account  # destructive: playground only, confirm first
```

Bulk CSV import/export (`sf data import bulk` / `sf data export bulk`) for
anything over a few hundred rows.

## Retrieve (org → files)

```bash
sf project retrieve start -o trailheadPlayground -m ApexClass:MyClass
sf project retrieve start -o trailheadPlayground -d force-app   # by source dir manifest
```

Retrieve before editing org-first artifacts (flows built in a prior UI
session) so the deploy in step 4 diffs against truth.

## Edge cases

- **Deploy passes, checker fails:** re-read the unit text for the exact
  label/API name/default value; checkers test the *requirement string*,
  not the spirit. Re-query org-side and compare character by character.
- **Test run red in playground:** read the failure before changing code —
  playgrounds accumulate other modules' data; a validation rule or
  required field from an earlier module is a common false cause.
- **Session expired mid-module:** stop and park. Re-auth is the user's
  browser step; note it in the status file.
- **Module wants a special org** (Agentforce playground, DE org features):
  that is a provisioning decision for the user, recorded as a blocker — the
  Prompt Builder / agent-auth modules are parked on exactly this.
- **Superbadge orgs**: the user earns superbadges himself
  per Salesforce policy. Never run challenge work there.
## Available connectors

Use `muse.connector_search` to find the current connector docs before following
recovered instructions.

## Guardrails

- Preconditions: Step 0 inventory is done and the target org alias is confirmed in the command before anything touches an org.
- Forbidden: any deploy, write, or challenge check against map-dev (sealed production); clicking Check Challenge / Verify, submitting quiz answers, or completing superbadge units — graded actions are the user's; credential workarounds of any kind.
- Stop conditions: the needed org is not Connected, or the default target-org differs from the intended alias — work stops and the exact blocker is reported; re-auth is a browser login and the user's step.
- user-escalation: new playground creation and any org provisioning decision are the user's, approved step by step.

## Outputs

- Artefacts: the org work itself (deploys, data moves, test runs in the throwaway org) plus a handoff note per unit naming the exact remaining user click.
- Homes: org-side changes live in the named throwaway org; files land in the SFDX project tree; the handoff note lands in the module status record of record.
- Formats: org-side state verified through sf queries and describe output is the contract — the handoff note quotes it.
- Verification: every claimed org change is re-queried org-side in the same session; a deploy or data move is done when the org says so under query, not when the command exits.
- Failure output: the exact blocker (org not Connected, wrong default alias, failed deploy message verbatim) — never a unit reported done on a command's exit code alone.
