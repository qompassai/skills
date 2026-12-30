# Threat model — the user's own Lua

Attack classes for Lua the user ships or runs. Each class:
the surface, the probe shape, and the defence pairing a finding
must land with. Own systems / written authorization only.

| # | Class | Surface | Probe shape | Defence pairing |
|---|---|---|---|---|
| 1 | Sandbox escape | environment table of an embedded layer | reach `debug`, `package.loaded`, `os`/`io`, string metatable from inside a sandboxed chunk loaded with the production environment | remove the reach; regression spec loads the chunk with the production environment and asserts the reach fails |
| 2 | Code-loading surfaces | `load`, `loadstring`, `loadfile`, `dofile`, `require` of writable paths | substitute or influence the loaded bytes; test whether precompiled bytecode is accepted where source checks were assumed | provenance check on loaded bytes; refuse bytecode where source is the contract; spec per surface |
| 3 | Debug-library reach | `debug.getupvalue`, `sethook`, registry access left available to hosted code | read or replace an upvalue of a host function from hosted code | strip or gate `debug` for hosted code; spec asserts upvalues are unreachable |
| 4 | FFI / interpreter abuse | LuaJIT `ffi` in a host process; interpreter as LOLBin | resolve and call a system API at runtime from a script host; observe what telemetry sees | `dev-lua-interpreter-defend-against-abuse`: behavioural detection (credential stores, memory reads, listeners, egress), allow-listing |
| 5 | Hostile metatables | host objects and data tables crossing the trust boundary | `__index`/`__tostring`/`__eq`/`__len` with side effects or lies passed into host logic | validate at the boundary; never trust metamethods on foreign tables; adversarial specs in the testing skill's split |
| 6 | Resource exhaustion | string/table growth, `string.match` patterns, metatable recursion | input at and past each named bound; catastrophic pattern against the matcher; recursion depth attack | named bounds enforced and tested at/past the bound; pattern and depth limits |
| 7 | Memory analysis | the user's Lua processes from outside | Cheat Engine-class read/write of process state via the project bridge, designated target process only | `dev-lua-memory-analysis-defend`: detection surfaces and hardening for shipped software |
| 8 | AI-agent pattern | hosts executing generated or remote-supplied Lua | attack the tasking channel and execution environment; observe egress and runtime-resolved API behaviour | `dev-lua-ai-agent-defend-against-malware`: egress control, runtime telemetry, host-binary hunting |

Notes:

- Class 1–3 probes run against the production environment table
  and the target build of record; a test-only sandbox proves
  nothing about production.
- Bytecode acceptance (class 2) is decided per runtime: where a
  host accepts precompiled chunks, source-level review of what
  may be loaded is void — record the runtime's actual behaviour,
  observed by probe.
- Every confirmed row lands as: probe (kept), finding record,
  defence entry, regression spec. A row with no probe run is
  recorded as untested with its reason, never as passed.
