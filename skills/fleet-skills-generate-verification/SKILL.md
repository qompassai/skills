---
name: fleet-skills-generate-verification
description: "Generate a project-local skill that drives a real app the way a user does (launch, doctor, drive, evidence, cleanup) plus a feature map that names every user entry point and the end state that proves it works. Use when a repo has no scripted way to prove UI, CLI, TUI, MCP server, or service behaviour, or when each session re-discovers how to run and exercise the same app. Not for proving code properties; that is fleet-skills-generate-formal-verification."
license: MIT
compatibility: Requires read access to the target repo and its documented run route; no Docker or Podman.
allowed-tools: Read Grep Glob Bash Write Edit
metadata:
  domain: software-development
  phi_handling: none
---

# Create a Verification Skill

A test suite checks the code. This checks the app: start the real
thing, use a feature as a user would, and keep the evidence. The output
is a skill stored with the repo, written for an agent who arrives cold,
mid-task, and has never seen the app.

## 1. Interview the repo

Answer from the code. Ask the user only what you cannot observe.

- **Surface.** What does a user touch? Pick the primary one, note the rest.
- **Run.** The repo's own documented command, with ports, environment
  variable names, seed data, and auth. Names of secrets only, never values.
- **Drive.** Existing harnesses first. Otherwise: Playwright for web,
  tmux or a PTY for CLI and TUI, a stdio client for an MCP server
  (`ai-mcp-mcp-skill-async-validate-server-contract`), `ai-mcp-mcp-skill-over-mcp-async-operate-seahawk` for a desktop GUI,
  plain HTTP for a service.
- **Observe.** Screenshots, transcripts, response bodies, logs, exit
  codes, files written, rows stored.
- **Isolate.** Can two instances run side by side? If not, the skill
  must refuse to drive an instance it did not start.

If the checkout does not build or start, report that precisely first. A
skill written against a broken base teaches wrong steps.

## 2. Write the skill

Put it where the repo already keeps skills. If it keeps none, make an
estate custom skill named `local-<repo>-verify`, with the repo's path in
its body. Every section holds real commands, with no placeholders.

- **Launch.** The exact command from an empty data directory, how to
  tell the app is usable (not only that a process answers), and the
  teardown. For a short-lived CLI: build once, then one fresh session
  per drive.
- **Doctor.** One read-only check: process up, right build, port owned
  by this run, auth valid. Run it first whenever anything looks off.
- **Drive.** Real selectors and commands. Prefer accessible names,
  data attributes, prompt strings, and route paths over coordinates.
- **Evidence.** What to capture and where it lives. Use the real user
  path, not test-only setters. Capture the action and the resulting
  state. Check side effects with a second, read-only view. Verify what
  a dry-run mode skips by watching files and network, not by its name.
- **Cleanup.** Stop only what this run started, by recorded PID, unit,
  or session, never by process name. Evidence survives cleanup.
- **Helpers.** Scripts are executable and their invocation is shown.

## 3. Seed the feature map

Add a `features` directory beside the skill: an index, and one file per
user-facing feature, starting with the top three to five. Each file has
one paragraph on the visible behaviour and then four headings:

1. **Sub-features**: one line and a short ID for each behaviour.
2. **How to get to it**: every user entry point.
3. **Driving it**: preconditions, then each user action paired with an
   exact command and an observable result.
4. **Gotchas**: traps that waste or invalidate a run.

A proof that drives one convenient entry point is incomplete when the
map lists others. A journey that lacks its precondition reports a
failure; never weaken the journey to make it pass. Keep implementation
details out of the map.

## 4. Prove it before handing it over

Run its own instructions once: launch, doctor, drive one mapped
feature, capture, clean up. Then confirm the evidence still exists. Run
the cleanup after every failed attempt too. Also break one thing on
purpose, such as a wrong port, and confirm that the doctor says no. A
skill that was never run is a draft, and is labelled so.

If you proved it on a stand-in for the real target, list each setup step
the stand-in did that the target will not. Those stay unverified.

## Estate fences

- No Docker or Podman. Toolchains come from the system, user-level
  installs, or a Nix flake.
- Long or heavy launches run as detached units under `fleet-job-guards-apply`.
- Audio is verified from files and is never played. Haptic output is
  never armed to verify anything. Image, motion, and voice quality stay
  the Owner's verdict: the skill captures them and does not grade them.
- SFW and NSFW apps get separate skills and separate evidence homes,
  labelled per `ai-mcp-mcp-skill-over-mcp-async-operate-bloch`.

## Hand off

Say what the skill covers, the one feature you drove with its evidence
path, the break the doctor caught, and what is mapped but not driven.
Upkeep is `fleet-skills-maintain-verification`.

## Validation

- `bespoke skill-verify` and `bespoke adapt-verify` results are in the
  lane record named below.
- Not done: no agent has been observed with and without this skill, and
  no verification skill has been generated with it yet. It is unrated
  under `fleet-skill-trust-record`.

## Provenance

Rewritten 2026-12-17 for the estate from `cursor/plugins`
(https://github.com/cursor/plugins),
`pstack/skills/create-verification-skill` and its feature-map example,
read at commit 21fd23b108e61ccfbc99f48a07a3168dbec8e052. MIT License,
Copyright (c) 2026 Lauren Tan.
Lane record: `~/.local/share/claude/skills-deep-pass-20261217/RECORD.md`,
for the hatch record pstack-review-20261217.

Estate changes: the fences above, the estate drive routes, the
deliberate doctor failure in section 4, and the estate skill home.

## Guardrails

- Preconditions: read access to the repo being interviewed, from its
  code and its own documented run command; the checkout builds or its
  failure has been reported precisely first.
- Forbidden: recording secret values (names only); driving an
  instance this run did not start when side-by-side instances are
  impossible; Docker or Podman; arming haptic output to verify
  anything; grading image, motion, or voice quality (the Owner's
  verdict — the skill captures, it does not grade).
- Stop conditions: the checkout does not build or start and the
  failure cannot be stated precisely; no isolated run is possible.
- Owner-escalation acts: commits and pushes follow the repo's and the
  Owner's rules, not this skill.

## Outputs

- Artefacts: a repo-local verification skill (Launch, Doctor, Drive,
  Evidence, Cleanup, Helpers, real commands, no placeholders) and a
  feature map (index plus per-feature files), plus a handoff naming
  coverage, the driven feature and its evidence path, the
  doctor-caught break, and mapped-but-not-driven features.
- Verification: the skill's own instructions run once end to end,
  including one deliberate break the doctor must catch; evidence
  confirmed present after cleanup.
- Failure output: a precise statement of the broken build/start or
  the impossible isolation — never a skill written against a broken
  base.

## Citation pin (Step 0, 2026-12-28)

Source pinned: pstack **0.15.51**, cursor/plugins @
572c11662fb2a377c3704d21a73bd0ab1034459f, checkout of record hatch
`~/workspace/cursor-plugins-review-20261217/repo/pstack`. Grill
receipts: hatch
`~/workspace/skill-registry-grill-20261228/waves/step0/receipts/fleet-skills-generate-verification/`.

## Trigger-scoped loading

This skill loads only when its trigger fires — a request the
description names. It is not an always-loaded standard; the estate
verification standard of record is `verify-session-evidence`, and
this skill is its generation/upkeep route, loaded on demand only.
