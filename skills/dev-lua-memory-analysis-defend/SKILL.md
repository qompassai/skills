---
name: dev-lua-memory-analysis-defend
description: >-
  Defend against Cheat Engine-class memory tooling: the detection
  surfaces for process-memory access, DLL injection, hardware
  breakpoints, and hypervisor/kernel (DBVM/DBK) techniques, plus
  hardening for MCP bridges and other full-control analysis
  channels. Use when protecting software you ship or systems you
  oversee. Trigger keywords: anti-cheat, DBVM detection, injection
  detection, hardware breakpoints, memory tampering, EDR.
---

# Defence — memory-analysis tooling (Cheat Engine class)

The defence pair for `ai-mcp-mcp-skill-over-mcp-async-drive-cheatengine`. The same bridge
the project uses for reverse engineering is, pointed at software
you ship or systems you defend, the canonical memory-tampering
toolkit. Defend in layers, and be honest about which layer each
technique actually reaches.

## The technique classes and their surfaces

- **User-mode memory access** — opening a target process and
  reading/writing its memory, value scanning, pointer-chain
  following. Surfaces: process-handle telemetry (who opens whom,
  with what access rights), unexpected cross-process read/write
  volume, and scanning-shaped access patterns (broad sequential
  reads of a process's regions).
- **Code injection** — DLL injection, remote code execution,
  allocated executable memory, protection changes
  (`set_memory_protection`, `full_access`). Surfaces: remote
  thread creation, executable private memory appearing in a
  process that did not allocate it in its own image's pattern,
  protection flips to executable on written regions.
- **Hardware breakpoints and data breakpoints** — "what writes to
  this address" debugging without modifying code. Surfaces:
  debug-register state on threads, anomalous breakpoint density;
  note that hardware breakpoints are specifically chosen because
  they leave no code bytes to checksum — integrity checks on code
  pages do **not** cover this class.
- **Hypervisor/kernel class (DBVM/DBK)** — a hypervisor beneath
  the OS ("Ring -1") tracing execution invisibly to the guest,
  kernel drivers reading physical memory via CR3, bypassing
  user-mode memory protections entirely. Surfaces are thin by
  design: hypervisor presence/timing artefacts, unexpected
  unsigned or test-signed drivers, and the operational fact that
  user-mode defences cannot see this layer at all. Defence here
  is platform-level: driver allow-listing, Secure Boot and
  hypervisor-protected code integrity, and keeping this class
  off production machines by policy — not an in-process check.
- **Input and window manipulation** — synthetic key presses and
  window messages driving a target's UI. Surfaces: input arriving
  without corresponding HID activity, message patterns at machine
  regularity.

## Protecting the analysis channels themselves

Any MCP bridge or automation channel into a powerful tool is a
full-control path and is defended as one:

- Bind bridges to the local session or loopback; a relay with no
  authentication (the CE bridge's TCP relay is one) never faces a
  shared network, and exists only for the session's duration.
- Dangerous tools stay behind explicit opt-in flags, off by
  default (the bridge's `CE_MCP_ALLOW_SHELL` is the pattern);
  audit your own tooling for the equivalent switches.
- The analysis machine is sacrificial and isolated: kernel-level
  tooling can crash the host (the CE project documents a
  `CLOCK_WATCHDOG_TIMEOUT` BSOD from one of its own settings
  combinations) and a bridged, agent-driven CE is a pivot if the
  agent's channel is compromised.

## For software you ship

- Assume a determined user-side analyst can read and modify your
  process's memory; design so that client-side values are not
  authoritative (server-side validation for anything that
  matters), and treat client integrity checks as a cost-raiser,
  not a guarantee.
- Protect secrets accordingly: keys and credentials that must
  exist in client memory are extractable by this tool class —
  the memory-search-for-secrets technique in
  `dev-lua-pentest-script-engagements` is the same capability from the
  other side. Short lifetimes, minimal residency, no reuse
  across trust boundaries.
- Log tamper signals server-side where the architecture allows:
  impossible value progressions and timing are often more
  durable evidence than any client-side detection.

## Verification

Verify detections the authorized way: on an isolated analysis
machine, run the bridge's own workflow against a sacrificial
target (scan → breakpoint → injection) and confirm each layer's
telemetry records what it claims to record. The DBVM layer's
expected result is documented absence — record that as the
finding and let platform controls carry it.

## Companions

- `ai-mcp-mcp-skill-over-mcp-async-drive-cheatengine` — the tool pair.
- `dev-lua-interpreter-defend-against-abuse` — the behaviour-over-
  signature discipline shared across this set.
- `dev-lua-autonomous-agent-defend` — governing agent-driven
  tooling on your network generally.
