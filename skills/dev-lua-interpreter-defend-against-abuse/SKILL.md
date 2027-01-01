---
name: dev-lua-interpreter-defend-against-abuse
description: >-
  Defend against Lua/LuaJIT interpreter abuse: treat unexpected
  script hosts as a LOLBin-class risk, detect behaviour instead of
  signatures (credential-store access, memory reads, capture APIs,
  listeners, registry tampering), and harden with allow-listing,
  credential protections, and egress control. Use when hardening
  systems you oversee or writing detections. Trigger keywords:
  LuaJIT detection, LOLBin, interpreter abuse, EDR telemetry, FFI.
metadata:
  origin_lane: lua-skills-set-20261218
  domain: infrastructure
---

# Defence — Lua interpreter abuse

This is the defence pair for `dev-lua-pentest-script-engagements`: every
technique that skill teaches on authorized engagements is a
detection or hardening entry here. The governing fact, from the
offensive sources themselves, is that the technique's selling
points — few signatures, in-memory bytecode, native APIs resolved
at runtime so they never appear in an import table — mean
**static, signature-based detection structurally underperforms**.
Defend at the behaviour and telemetry layer.

## The core detection principle

- The signal is never "Lua is present." Legitimate LuaJIT is
  everywhere: games, Neovim, OpenResty/nginx, Redis, tooling you
  run yourself. The signal is **an unexpected host process
  reaching for sensitive capabilities**: an unsigned or
  user-writable-path interpreter (above all a custom embedded
  interpreter binary) that opens listeners, reads credential
  stores, reads other processes' memory, or drives capture
  devices.

- Baseline before you alert: inventory where Lua/LuaJIT
  legitimately exists on each system you oversee, which binaries
  embed it, and what they normally do. Detections written without
  that baseline are noise generators.

## Behavioural detections (whoever the caller is)

Alert and log on these behaviour classes, attributed to the host
process, independent of file signatures:

- **Credential access** — reads of the OS credential vault,
  SAM/LSASS-class access, boot-key material. Legitimate callers
  are a short, enumerable list.
- **Cross-process memory reads** — one process systematically
  reading another's memory, especially paired with string
  searching (the memory-search-for-secrets pattern).
- **Capture sequences** — microphone, webcam, screen-capture, and
  keyboard-capture API sequences from a process with no
  user-facing capture feature; correlate with the OS privacy
  indicators and permission grants.
- **Listeners and egress** — a script host binding a listening
  socket, or making outbound connections inconsistent with its
  purpose. A bound shell is a behaviour, not a file.
- **Registry tampering** — writes/deletes in autostart and
  security-relevant keys by an interpreter host.
- **Hidden-window process creation** — a script host spawning
  children with suppressed windows.

## Telemetry to have in place

- EDR/process telemetry that records **runtime-resolved API
  behaviour** (ETW-class sources, API monitoring), not just image
  loads and import tables — the FFI mechanism is specifically
  invisible to import-based analysis.
- Script-content telemetry where the platform offers it
  (AMSI-style integration) for interpreter hosts; generated or
  downloaded script text in process memory, crash dumps, and EDR
  buffers is an artefact class worth hunting after an alert.
- Host-binary hunting: an embedded LuaJIT (vendored VM strings and
  structures) inside a binary with no expected scripting role is
  a huntable static trait of the *host*, even when no payload
  exists on disk.

## Hardening

- **Application allow-listing** for interpreter binaries and for
  executables launched from user-writable paths; a custom embedded
  interpreter should not run at all on a managed endpoint unless
  it is on the list.
- **Credential protections on**: Credential Guard-class isolation,
  LSASS protection, vault access restricted — then verify with the
  authorized tests in the offensive companion, not by assumption.
- **Permission auditing** for webcam/microphone/screen capture,
  reviewed on a schedule; unexpected grants are findings.
- **Egress filtering**: unexpected listeners and outbound
  connections from non-browser, non-service processes are denied
  or alerted by default policy, not discovered after the fact.
- **Constrain the interpreter surface in your own products**: the
  Tiger Style Lua guide §18 capability rule — untrusted Lua never
  receives `os`, `io`, `debug`, `package`, `ffi`, or process
  execution — and an empty `load()` environment is not a sandbox.
  Apply it to every estate tool that embeds Lua (skillhost's
  confined `host.*` bridge is the estate's worked example).

## Verification loop

Each detection above is verified the same way: run the paired
authorized technique from `dev-lua-pentest-script-engagements` in the lab,
confirm the telemetry fires and attributes correctly, then confirm
the production rule matches the lab rule. A detection that has
never been fired by the real technique is a hope, not a control.

## Companions

- `dev-lua-pentest-script-engagements` — the offensive pair.
- `dev-lua-ai-agent-defend-against-malware` — the same posture extended to
  LLM-generated code and autonomous agents.
- `dev-lua-memory-analysis-defend` — the memory-tooling
  (Cheat Engine class) detection surface.

## Guardrails

- Preconditions: the systems hardened or hunted on are the reader's own or under their oversight, and every verification run uses the paired authorized technique in the lab under the pentest pair's engagement discipline.
- Forbidden: blocking all Lua presence as the defence (legitimate embedded Lua is inventoried and allow-listed, not banned); relying on static signatures for a class whose selling point is having few; treating an empty load() environment as a sandbox; shipping a detection that has never been fired by the real technique.
- Stop conditions: the lab technique does not fire the detection, or fires it without correct attribution — the rule is not promoted to production and the gap is named; the production rule differs from the verified lab rule — the verification is void and rerun.
- Owner-escalation acts: changing production allow-listing or credential protections on systems others depend on, and any use of the paired offensive techniques outside authorized engagements, are the Owner's acts; this skill detects and hardens inside the gates.

## Outputs

- Artefacts: the defence set — the baseline inventory of legitimate Lua/LuaJIT presence, the behavioural detection rules (credential-store access, memory reads, capture APIs, listeners, registry tampering), the telemetry requirements, and the hardening set (allow-listing, credential protections, egress control, interpreter-surface reduction) — plus the verification-loop result per detection.
- Homes: the inventory, rules and hardening artefacts in the homes the calling brief names; verification results in the calling lane's record.
- Formats: detections in the telemetry stack's native rule form, each named for the behaviour it fires on (never a signature hash); the inventory as a named list of hosts, binaries and owners.
- Verification: the Verification loop per detection: the paired authorized technique runs in the lab, the telemetry fires and attributes correctly, and the production rule is confirmed identical to the lab rule.
- Failure output: the detection that did not fire named with the lab evidence — never a detection described as a control on hope.
