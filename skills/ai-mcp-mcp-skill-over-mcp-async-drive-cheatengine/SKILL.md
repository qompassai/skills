---
name: ai-mcp-mcp-skill-over-mcp-async-drive-cheatengine
description: >-
  Use the Cheat Engine MCP bridge (MIT) for memory analysis and
  reverse engineering: Python MCP server over a named pipe or TCP
  relay to a Lua bridge inside Cheat Engine, ~180 tools for
  scanning, pointer chains, disassembly, breakpoints, and structure
  dissection. Use for estate RE work on your own systems and
  binaries. Trigger keywords: Cheat Engine, MCP bridge, memory
  scan, pointer chain, AOB, dissect structure, DBVM.
compatibility: Requires Cheat Engine 7.6+ with ce_mcp_bridge.lua loaded, and the Python MCP server (mcp_cheatengine.py, FastMCP) — the Windows named pipe \\.\pipe\CE_MCP_Bridge_v99 needs pywin32 on Windows; from another host the TCP relay (ce_tcp_relay.py) carries the bridge instead.
metadata:
  origin_lane: lua-skills-set-20261218
  domain: reverse-engineering
  aspect: memory-analysis
  content_label: privileged-ops
---

# Cheat Engine MCP bridge — agent-driven memory analysis

One job: drive Cheat Engine (CE) from an agent, through the
miscusi-peek cheatengine-mcp-bridge (**MIT**), for the estate's
reverse-engineering and memory-analysis work — the same work the
fathom lanes do on game binaries. Bridge version of record at
authoring: v12.0.0, CE Lua side written against CE 7.6 docs.

**Scope: your own systems, your own binaries, and binaries you are
authorized to analyse. The bridge is a full-control channel into
CE — read the security section before the tool list.**

## Architecture — two halves, one pipe

```text
AI agent (MCP client)
  │  MCP, JSON-RPC over stdio
  ▼
mcp_cheatengine.py        Python MCP server (FastMCP)
  │  Windows named pipe \\.\pipe\CE_MCP_Bridge_v99 (async)
  │  — or the TCP relay (ce_tcp_relay.py) from another host
  ▼
ce_mcp_bridge.lua         Lua bridge inside Cheat Engine
  ├─ worker thread: blocking pipe I/O
  └─ main thread: GUI + CE API (the two are synchronised)
  ▼
target process
```

- Native transport is Windows-only (the pipe needs `pywin32`).
  The TCP relay lets the MCP server run elsewhere (VM, container,
  Linux, WSL) — and moves the trust boundary with it (below).
- Load sequence: open CE (enable DBVM only if DBVM tools are
  wanted) → execute `ce_mcp_bridge.lua` in CE (File → Execute
  Script, or `dofile(...)` from a cheat-table script) → register
  the Python server in the MCP client config → restart the client
  → verify with the `ping` tool (`process_id: 0` is normal until
  a process is attached).

## The Lua lessons inside the bridge

Two patterns worth teaching in their own right:

- **Thread discipline**: the bridge's blocking-I/O worker thread
  must not call the CE API directly; it hands work to the main
  (GUI) thread and synchronises. That is the canonical pattern for
  any CE Lua automation — and a Tiger Style Lua point (guide §21:
  know which thread owns which state).
- **The 200-local chunk limit**: CE Lua caps a chunk at 200 local
  variables, so the bridge deliberately declares its command
  handlers as globals and is loaded from disk via `dofile(...)`
  rather than pasted into a cheat table. When your own CE Lua hits
  "too many local variables", this is why, and this is the fix.

## Tool surface (categories, not the full ~180)

- **Memory**: `read_memory`, `read_integer`, `read_string`,
  `read_pointer_chain` (`[[base+0x10]+0x20]+0x8`), `scan_all`,
  `aob_scan`.
- **Analysis**: `disassemble`, `analyze_function`,
  `dissect_structure` (automatic field/type detection),
  `get_rtti_classname`, `find_references`, `find_call_references`.
- **Debugging**: `set_breakpoint`, `set_data_breakpoint`
  (hardware), `start_dbvm_watch` (hypervisor tracing).
- **Process**: `open_process`, `get_process_list`,
  `create_process`, pause/unpause.
- **Allocation & injection**: `allocate_memory`, `free_memory`,
  `set_memory_protection`, `inject_dll`, `execute_code`.
- **Symbols & assembly**: `register_symbol`, PDB support,
  `assemble_instruction`, `compile_c_code`, hook-script
  generation.
- **Cheat Table**: `load_table` / `save_table` (`.CT`),
  `get_address_list`.

The authoritative inventory is the repo's
`AI_Context/MCP_Bridge_Command_Reference.md` — the README table is
a sample. The canonical RE workflow the tools compose into:
value scan → changed-value rescan (narrowing) → data breakpoint
on "what writes to this" → disassemble the writer → AOB signature
that survives updates.

## Security — the bridge is a control channel

- **Anyone who can reach the bridge can control CE**, and CE can
  read/write any process it attaches to. The native pipe inherits
  the Windows session's trust; the **TCP relay has no described
  authentication** — bind it to loopback or a trusted interface
  only, exactly as its own README warns, and tear it down after
  the session.
- `run_command` / `shell_execute` are gated behind
  `CE_MCP_ALLOW_SHELL=1`, off by default — arbitrary code
  execution risk, in the project's own words. Leave it unset
  unless a task specifically needs it, and unset it after.
- DBVM/DBK tools are kernel/hypervisor-level: physical-memory
  reads via CR3, "invisible" tracing. The project itself documents
  a BSOD hazard — CE's "Query memory region routines" setting must
  be disabled or scans against protected pages can
  `CLOCK_WATCHDOG_TIMEOUT` the host. Use DBVM on a sacrificial
  analysis machine, never a daily driver.
- The detection side of every capability here (injection,
  hardware breakpoints, hypervisor presence, CR3 reads) is
  `dev-lua-memory-analysis-defend`.

## Companions

- `dev-lua-memory-analysis-defend` — the defence pair.
- `ai-mcp-mcp-skill-over-mcp-async-drive-fathom`, `ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games` — the estate's own
  RE MCP and extraction discipline this bridge complements.
- `dev-lua-tiger-style-apply-tiger-style` — the style and threading discipline
  for any CE Lua you write yourself.

## Guardrails

- Preconditions: the target is the operator's own system and own binaries, or binaries the operator is authorized to analyse, and the bridge has been verified live with the `ping` tool after the load sequence (CE open → bridge Lua executed → server registered → client restarted).
- Forbidden: using the bridge on systems or binaries outside the operator's authorization — the bridge is a full-control channel into CE (memory read/write, code execution in the target); enabling DBVM tools when the task does not name them; calling the CE API from the bridge's blocking-I/O worker thread (work is handed to the main thread, always).
- Stop conditions: the ping does not answer, or the attached process is not the process the task names — stop and name it; no scan or write proceeds against an unverified attachment.
- Owner-escalation acts: any target or use outside the operator's own systems and authorized analysis stays an Owner act; the bridge's scope is never widened from inside this skill.

## Outputs

- Artefacts: the Cheat Engine session results through the bridge: scan results and narrowed address lists, pointer chains, disassembly, and breakpoint observations, in the bridge tools' own result shapes.
- Homes: the calling lane's record home; this skill writes nothing of its own
- Formats: the bridge tools' own result shapes, with addresses and values quoted exactly as returned.
- Verification: the canonical narrowing workflow is the verification shape: a value scan narrows by changed/unchanged passes against the live process, and an address is only carried forward while it survives the narrowing.
- Failure output: the tool's refusal verbatim, naming the target it failed on
