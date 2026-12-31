---
name: dev-lua-redteam-attack-code
description: >-
  Red-team the Owner's own Lua: adversarial testing of Lua code,
  embedded scripting layers, and interpreter hosts the Owner ships
  or runs. Covers the Lua threat model (sandbox escapes,
  load/loadstring and bytecode surfaces, debug library and FFI
  reach, hostile metatables, resource exhaustion), the attack
  harness in Lua pentest idiom, and evidence discipline under the
  estate engagement rules. Own systems and written authorization
  only. Use when attacking, auditing adversarially, or hardening
  the Owner's Lua applications, plugins, or embedded interpreters.
  Trigger keywords: Lua red team, sandbox escape, loadstring,
  LuaJIT FFI abuse, interpreter abuse, embedded Lua security.
compatibility: >
  Requires the Owner's own Lua code, embedded scripting layer, or interpreter host — or a system under written authorization for the engagement — the Lua runtime under test in its production environment-table form, and the security-* engagement method family this skill composes. No authorization, no engagement.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# Red-teaming the Owner's own Lua

One job: attack the Lua the Owner owns — his applications, his
Neovim plugins, his embedded scripting layers — the way an
adversary would, so the fences are tested before someone else
tests them. Sheepdog posture: this is the flock's own fences,
under the estate's engagement rules. **Authorization scope: the
Owner's own systems, or systems under written authorization for
the engagement, only.** Engagement method is the `security-*`
family's (`security-engagement-govern-run`,
`security-redteam-hackerone-run`, `security-wstg-run-checklist`
as fits); this skill carries the Lua-specific threat model and
harness, composing that method, never replacing it.

This skill is an ADAPT: it composes
`dev-lua-pentest-script-engagements` (Lua as the attacker's
scripting instrument), `dev-lua-ai-agent-assess-threats` (the
LLM-generated-code-in-an-embedded-interpreter pattern), and the
defence set — `dev-lua-interpreter-defend-against-abuse`,
`dev-lua-memory-analysis-defend`,
`dev-lua-ai-agent-defend-against-malware`,
`dev-lua-autonomous-agent-defend` — pointed inward. Every attack
class below is run paired with its defence entry: a finding is
not finished until the defence side has a detection, a hardening,
or a regression spec answering it.

## The Lua threat model

The full table is in
[references/threat-model.md](references/threat-model.md). The
classes that decide most engagements:

1. **Sandbox escape.** An embedded layer is only as closed as its
   environment table. Probe what a sandboxed chunk can actually
   reach: `getmetatable("")` string-library reach, `debug`
   (upvalue and registry access undoes most hand-rolled
   sandboxes), `package.loaded` walks back to the real globals,
   `os`/`io` left in by inheritance, and metatable chains on
   host-provided objects. Test the production environment table,
   not a test-only approximation of it.
2. **Code-loading surfaces.** Every `load`, `loadstring`,
   `loadfile`, `dofile`, and `require` of a writable path is a
   code-execution decision: who controls the bytes, who controls
   the environment argument, and is precompiled bytecode accepted
   (bytecode is not data — a crafted chunk bypasses source-level
   checks and, on some runtimes, type assumptions). Map each
   surface, its input provenance, and its environment.
3. **Interpreter abuse as a LOLBin.** A Lua/LuaJIT host on a
   system is a scriptable native-code bridge — FFI resolves
   system APIs at runtime, so they never appear in an import
   table. Against the Owner's own hosts, demonstrate the reach
   (per `dev-lua-pentest-script-engagements`), then hand the
   behaviour to `dev-lua-interpreter-defend-against-abuse`:
   detection is behavioural — credential-store access, memory
   reads, listeners, egress — because signatures structurally
   underperform here.
4. **Memory analysis.** Cheat Engine-class tooling against the
   Owner's own processes (the estate's own bridge included):
   what state is readable or writable from outside the process,
   and what that buys an attacker. Defence pair:
   `dev-lua-memory-analysis-defend`.
5. **Resource exhaustion.** Lua's dynamic growth is the surface:
   unbounded string concatenation, table growth from external
   input, catastrophic patterns (`string.match` on hostile
   patterns), deep recursion through metatables. Every named
   bound in the target gets an attack at the bound and past it.
6. **AI-agent pattern.** Where a host executes generated or
   remote-supplied Lua (the Luai pattern,
   `dev-lua-ai-agent-assess-threats`), the payload file does not
   exist: the surfaces are egress, runtime-resolved API
   behaviour, and the host binary's composition. Attack the
   tasking channel and the execution environment, not a payload.

## The harness

- **Instrument:** Lua itself, per
  `dev-lua-pentest-script-engagements` — probe scripts are small,
  logged, and kept as engagement artefacts; each probe names the
  threat-model class it tests and the target surface.
- **Reproduction first.** A finding is a runnable probe against
  the named target build plus its observed result — never a
  claim from reading code alone. Investigate-and-reproduce
  before any cure is proposed; the confirmed mechanism is what
  the defence is built against.
- **Containment:** probes run against a designated target (the
  Owner's test host, an isolated seat, a copy of the plugin
  tree) — never against a live editor session or a production
  store. Probes that load code run with the target's real
  environment table and the engagement's stated bounds.
- **Evidence:** each finding records target and version, probe,
  observed result, the defence entry that answers it, and the
  regression spec (written under
  `dev-lua-testing-write-tests`) that keeps the escape closed
  after the fix.

## From finding to fix

Fixes land in the target's own tree under its normal discipline
(Tiger Style Lua, TDD where the fix is behavioural), and the
defence skills are updated when a finding teaches a new
detection or hardening. A fix without its regression spec is a
finding waiting to recur; a probe deleted after the run is
evidence destroyed — probes are engagement records, kept.

## Dynamic tool loading

Default surface: the target interpreter (`lua5.1`/LuaJIT or the
host binary), probe scripts, the engagement record. Load the
memory-analysis bridge only for the memory class, on a
designated target process; load FFI probes only where the
threat-model row calls for interpreter-abuse reach; load network
tooling only inside the engagement's stated scope.

## Gate

- Every threat-model class in scope has a probe run or a named
  reason it does not apply to this target — no silent skips.
- Every confirmed finding carries its reproduction, its defence
  pairing, and its regression spec (or a named residual with its
  reason).
- The engagement record states authorization, target, bounds,
  and results, per the `security-*` engagement family.
- Re-run after fixes: each previously confirmed probe now fails
  against the fixed build, observed, not assumed.

## Pitfalls

- **Testing a toy sandbox** — probing a simplified environment
  table instead of production's proves the toy is safe. Catch:
  probes load the production environment table by name.
- **Source-only findings** — "this looks escapable" without a
  running probe is a hypothesis, not a finding. Catch:
  reproduction first, or the item is recorded as untested.
- **Attack without the defence pairing** — a red-team run that
  produces exploits but no detections, hardenings, or regression
  specs leaves the flock weaker (the probes exist, the fences
  unchanged). Catch: the gate's pairing requirement.
- **Scope drift** — techniques proven on the Owner's host get
  pointed at a third-party system "to check". Never: outside
  written authorization there is no engagement.

## Guardrails

- Preconditions: authorization is confirmed first — the Owner's own systems, or written authorization for the engagement — and the target and bounds are stated in the engagement record before any probe runs.
- Forbidden: probing a third-party system without written authorization; probing with a simplified environment table instead of production's; filing a source-only suspicion as a confirmed finding; leaving a confirmed escape without its defence pairing and regression spec.
- Stop conditions: authorization is absent or ambiguous, the production environment table cannot be loaded, or a probe's effects cannot be bounded — stop; outside written authorization there is no engagement.
- Owner-escalation acts: widening scope to a new target or system is the Owner's (or the authorizing owner's) act; adopting a finding's fix into a shipped product follows that product's own route.

## Outputs

- Artefacts: the engagement record: authorization, target, and bounds; per threat-model class, the probe run (or the named reason it does not apply), each confirmed escape as a runnable reproduction, its defence pairing, and its regression spec.
- Homes: the engagement record in the home the engagement names; reproductions and regression specs with the target's own test tree (dev-lua-testing-write-tests carries the specs).
- Formats: probes as runnable Lua scripts loaded with the production environment table; findings as a written per-class account pairing reproduction, defence, and spec.
- Verification: the Gate worked line by line: every in-scope class probed or named not-applicable, every confirmed probe re-run after its fix and observed failing, and the record stating authorization, target, bounds, and results.
- Failure output: the unprobed class, unreproduced suspicion (labelled a hypothesis), or unpaired finding named — never a class silently skipped or a fix claimed without the re-run.
