---
name: dev-gdscript-redteam-attack-games
description: >-
  Adversarially test the Owner's own Godot 4 games and apps:
  save and state tampering (edited user:// saves, replayed old
  versions, corrupted dictionaries), RPC and network abuse
  (unauthenticated any_peer calls, forged peer ids, replicated-state
  spoofing), and resource and script injection (untrusted .tres or
  pack loading, load() of user-controlled paths, Expression
  evaluation of external strings). Evidence discipline throughout:
  reproduce first on an isolated copy, record the exact steps and
  the build hash, rate the finding, hand back the fix surface. Own
  builds only. Trigger keywords: red team Godot, save tampering,
  RPC abuse, multiplayer security, resource injection, Godot
  penetration test, cheat resistance.
license: MIT
compatibility: >
  Requires the Owner's own Godot 4 game or app as the target, an isolated copy with a throwaway user:// for every attack run, and the build identifier recorded for each finding. Attacks never run against a live server, another player's session, or a third-party build.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# GDScript red team — attacking the Owner's own Godot games

One job: find out how the Owner's own Godot game breaks under a
hostile player or a hostile peer, before anyone else does —
sheepdog work: attack your own flock's fences. The targets are
the three surfaces a Godot game actually exposes: the save file
the player controls, the network the peer controls, and the
resources and code paths that load external content.

**Bounds.** Own builds only: estate Godot projects, or builds the
Owner has explicitly named for the engagement. Never a third-party
game, never a live service or another player's session, never a
build whose provenance is unclear. The engagement method comes
from the `security-*` family — `security-engagement-govern-run`
for scope and rules of engagement, `security-source-first-audit-run`
for the source-led pass, `security-wstg-run-checklist` and
`security-asvs-commission-review` where their categories map. This
skill carries the Godot-specific threat model and harness; the
full surface table is in
[references/threat-model.md](references/threat-model.md).

## Evidence discipline

- **Investigate and reproduce first.** A finding exists when a
  scripted attack reproduces it on an isolated copy of the build —
  never from code reading alone, never from a symptom. The
  reproduction script is the finding's evidence.
- **Isolated copies only.** Attacks run against a scratch copy of
  the project and a throwaway `user://` directory. The original
  project, its real saves, and any live profile are never the
  test bed.
- **Recorded exactly:** build identifier (project version and
  source hash where available), attack steps or script, observed
  result (state before/after, log lines), and the verdict —
  confirmed, not reproduced, or blocked by a named control.
- **Every finding names its fix surface:** the validation,
  authority check, or loader restriction that closes it, stated
  as a change the build skill can make — findings without a fix
  surface are notes, not findings.

## The three surfaces

1. **Save and state tampering.** The player owns `user://`, so
   every save is hostile input: edit values (currency, unlocks,
   stats) in the stored form — `ConfigFile` text, JSON, or
   `store_var` binary — corrupt individual fields, delete keys,
   replay an older save over a newer one, and feed future-version
   or wrongly-typed dictionaries to the loader. The game passes
   only if loading validates version, shape, and ranges and
   rejects or clamps visibly; a checksum or signature is a speed
   bump, and the report says so — the real question is whether
   tampered state produces an advantage the design forbids.
   In-memory state is the same surface: exported variables and
   autoload state a cheat tool or a debug console can set get the
   same treatment where the design claims integrity.
2. **RPC and network abuse.** In Godot multiplayer, any peer can
   call any `@rpc("any_peer")` function with any arguments and a
   forged sender claim the API does not authenticate. The harness
   stands up a hostile peer (a second headless instance with an
   attack script) and tries: calling authority-only RPCs, calling
   them out of order or state, oversized and malformed arguments,
   flooding call rates past the game's named bounds, and writing
   replicated state the authority should own. The game passes
   only if the authority validates sender, state, and arguments
   on every call — `multiplayer.get_remote_sender_id()` is an
   identifier, not a credential, and the report flags every place
   it is treated as one.
3. **Resource and script injection.** Trace every path by which
   external content becomes code or trusted data: `load()` or
   `ResourceLoader` on user-influenced paths, `.tres`/`.res`
   files from mods, downloads, or save slots (a resource can carry
   script references), `.pck` loading via
   `ProjectSettings.load_resource_pack`, `Expression` evaluation
   or `load()`-compiled GDScript from strings, and `OS.execute` /
   `OS.create_process` with composed arguments. The harness feeds
   each path a crafted artefact — a resource naming an unexpected
   script, a path escaping `res://`/`user://`, a string that is
   code where data was expected — and records what executed or
   loaded. Any route by which supplied content runs as code, or
   escapes its sandbox directory, is a critical finding.

Supporting surfaces — predictable `seed()` use where outcomes
must be unpredictable, debug/export differences (validation that
exists only in debug builds, `assert()` as a security control —
it is stripped on export), and update/download paths — are in the
threat-model reference.

## Procedure

1. Scope the engagement with `security-engagement-govern-run`:
   named build, named surfaces, isolated environment, stop
   conditions. Unscoped red-team work does not start.
2. Source-first pass: read the save module, the RPC surface, and
   every external-content loader; list candidate weaknesses
   before running anything.
3. Build the attack harness per surface: GUT tests or headless
   tool scripts for save/loader attacks, a hostile-peer project
   for RPC attacks. Each attack is a runnable artefact, kept with
   the record.
4. Run, reproduce, record per the evidence discipline. A result
   that cannot be reproduced on demand is downgraded to a note.
5. Report: findings with severity, reproduction, and fix surface;
   surfaces tested clean are named as tested-clean with their
   harness, not omitted. Residual line names every surface not
   exercised.

## Gate

- Every confirmed finding has a reproduction artefact that a
  second run confirms against the same build identifier.
- Coverage is counted: save fields attacked / save fields total,
  RPC entry points attacked / RPC entry points total, external
  loaders attacked / total — the fractions appear in the report.
- After fixes, the same harness re-runs: fixed findings fail to
  reproduce, and the re-run is recorded against the new build.

## Pitfalls

- **Attacking the debug build and reporting the export** — the
  exported build is the shipped surface; validate findings there,
  or name the build difference explicitly.
- **Treating a checksum as integrity** — an attacker who can edit
  the save can recompute its checksum. Report what tampering
  actually buys, not whether a naive edit is detected.
- **Code-reading verdicts** — "this looks exploitable" is a
  hypothesis. No reproduction, no finding.
- **Scope creep to live systems** — the moment an attack would
  touch a real server, another player, or a third-party build,
  stop: that is outside this skill's bounds, full stop.

## Guardrails

- Preconditions: the engagement is scoped before attacking — target build, surfaces in scope, isolation, and stop conditions recorded — and every attack runs on the isolated copy with its throwaway user://.
- Forbidden: attacking a live system, another player, or a third-party build; treating a checksum as integrity proof; reporting a code-reading hypothesis as a finding without a reproduction; attacking the debug build and reporting the result against the export without naming the difference.
- Stop conditions: an attack would touch a real server, another player, or anything outside the recorded scope — the engagement stops there, full stop; a finding that does not reproduce on a second run against the same build identifier is withdrawn to a suspicion.
- Owner-escalation acts: extending the scope to any networked or third-party target, and accepting a confirmed finding as a known risk, are the Owner's acts; this skill attacks only the Owner's own builds inside the recorded scope.

## Outputs

- Artefacts: the engagement report — confirmed findings each with a scripted reproduction artefact, the coverage fractions (save fields, RPC entry points, and external loaders attacked over their totals), and the post-fix re-run record against the new build identifier.
- Homes: the calling lane's record home; reproduction scripts and artefacts with the report, never in the target project's tree.
- Formats: one scripted attack per surface, re-runnable against a named build identifier; coverage reported as counted fractions, not adjectives.
- Verification: the Gate: every confirmed finding's reproduction is confirmed by a second run against the same build identifier, coverage fractions appear in the report, and after fixes the same harness re-runs — fixed findings fail to reproduce and the re-run is recorded against the new build.
- Failure output: an unreproduced item reported as a suspicion with its hypothesis named — never promoted to a finding on a class name or a code reading alone.
