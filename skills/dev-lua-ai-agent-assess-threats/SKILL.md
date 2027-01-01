---
name: dev-lua-ai-agent-assess-threats
description: >-
  Understand the Lua-based AI malware-agent pattern (the Luai
  proof of concept) at architecture level: clean embedded-interpreter
  host, remote tasking, just-in-time LLM-generated Lua executed in
  memory, and why it shifts detection to egress and runtime
  telemetry. Study subject for authorized testing and defence —
  never a construction recipe. Trigger keywords: Luai, AI malware
  agent, LLM-generated code, mlua, embedded LuaJIT, codegen implant.
metadata:
  origin_lane: lua-skills-set-20261218
  domain: research-and-evaluation
  language: lua
  content_label: offensive-security
---

# AI malware agents — the Luai pattern, studied as architecture

**Scope: this skill teaches recognition and analysis of a threat
pattern, for authorized testing of your own systems and for
defence. It is not a construction guide: no implant code, no
prompts, no evasion recipes. The defence pair is
`dev-lua-ai-agent-defend-against-malware`.**

## The source, honestly weighed

Luai is a single-author proof of concept described in one blog
post (Shellntel, Dylan Reuter, published 2025-06-06, updated
2025-11-05). **No code, no repository, and no licence were
released** — cite and paraphrase only. Its detection claims are
asserted, not measured: unlike its 2024 predecessor post (a
non-AI Rust+Lua loader, which did run a Defender/VirusTotal
comparison), the Luai post contains no detection test, no sample
task success rates, and an anecdotal, June-2025 model comparison.
Teach the architecture; do not repeat "very difficult to detect"
as a measured fact.

## The pattern (architecture level)

Name the class, not the instance: **a clean embedded-interpreter
host + remote tasking + just-in-time generated code + in-memory
execution**. Any host language and any embedded interpreter can
fill the slots; LuaJIT is this instance's choice.

- **The host is deliberately clean.** A small Rust binary embedding
  LuaJIT (via the `mlua` crate) contains no malicious code at all —
  it is a loader/executor shell. The malicious logic never exists
  in the binary and never lands on disk as a file; it is generated
  in transit and executed in memory.
- **Tasking is a beacon.** The host contacts a remote web interface
  at random intervals, receives a natural-language instruction,
  and returns a result after execution.
- **The LLM is a code generator, not an agent.** The instruction
  goes to a hosted LLM (o1 via API in the PoC); the returned Lua —
  using the FFI to reach any native API — is executed, and the
  result is read back from a designated result variable on the Lua
  stack. There is deliberately **no observation/reflection loop**:
  results are not fed back to the model, partly because doing so
  would send compromised-host data to a third-party provider.
- **Error recovery replaces reflection.** Because the model cannot
  see its own runtime errors, the host retries generation and
  execution up to a fixed number of attempts. Generated FFI code
  fails often — C↔Lua type fidelity (an exact named typedef is not
  a generic pointer) is the author's named problem — so the retry
  loop is load-bearing, and noisy.
- **Evasion properties claimed**: nothing malicious on disk to
  sign; FFI-resolved APIs absent from the import table; API
  activity originating inside a JIT VM rather than at ordinary
  compiled call sites. **Not described at all**: persistence,
  privilege escalation, lateral movement. As published, this is a
  tasking/execution PoC, not a full implant lifecycle.

## Why this matters to a tester

- The pattern removes the artefact class defenders rely on most:
  the payload file and the payload's static traits. What remains
  observable is the host binary's *composition* (an embedded
  scripting VM where none is expected), its *network shape*
  (beacon + hosted-LLM API egress), and its *runtime behaviour*.
- LLM generation is stochastic: expect error-laden, retry-heavy
  execution attempts — a noise signature, and also the reason no
  competent operator runs generated systems code unreviewed. On
  authorized work, treat any LLM-generated test code exactly that
  way: reviewed by a human, run in a lab first, logged like any
  other tool (see `dev-lua-pentest-script-engagements` methodology).
- Model refusal behaviour is a variable, not a constant: the post
  reports refusals from one provider and none (with worse code)
  from another, as of mid-2025. Any claim about what "the models"
  will or won't generate expires quickly; date every such claim.

## Terminology discipline

- "LLM code generation inside an implant" is not an agentic loop.
  Keep the terms separate in reports and briefings; the gap
  between them is where the detection opportunities live.
- Demand measured evidence before repeating any evasion claim —
  whose EDR, which version, what telemetry, what result. This
  source supplies the claim and partial predecessor evidence,
  never a Luai detection test.

## Companions

- `dev-lua-ai-agent-defend-against-malware` — the defence pair: egress control,
  runtime API telemetry, host hunting, provider telemetry in IR.
- `dev-lua-pentest-script-engagements` — the non-AI Lua offensive corpus
  whose task taxonomy this pattern automates.
- `dev-lua-autonomous-agent-defend` — the same defensive
  posture for autonomous pentest platforms (artex, Decepticon).

## Guardrails

- Preconditions: the work is authorized testing or defence on systems the reader oversees, and the source material has been weighed honestly first — what the Luai post asserts versus what it measured, with dates on every model-behaviour claim.
- Forbidden: turning this study into a construction recipe: no implant code, no prompts, no evasion recipes are produced from it; repeating 'very difficult to detect' or any evasion claim as a measured fact; conflating LLM code generation inside an implant with an agentic loop.
- Stop conditions: a request asks for buildable implant detail or evasion technique — the analysis stops at architecture level and routes to the defence pair; a detection claim cannot be tied to a named EDR, version, telemetry source and result — it is reported as unmeasured, not repeated.
- Owner-escalation acts: using this pattern's material beyond authorized testing and defence, or publishing an assessment that names a real organisation's exposure, are the Owner's acts; this skill studies and explains inside the gates.

## Outputs

- Artefacts: the threat assessment — an architecture-level account of the pattern (clean embedded-interpreter host, remote tasking, just-in-time generated code, in-memory execution), its observable surface (network shape, runtime behaviour), and an honestly-weighed evidence note separating asserted claims from measured ones.
- Homes: the report or briefing the calling brief names; working notes in the calling lane's record.
- Formats: prose with the terminology discipline of the skill (pattern class named, not just the instance; every model-behaviour claim dated), citing the source post by author and date — cite and paraphrase only, as no code or licence was released.
- Verification: each detection or evasion claim in the assessment is checked against a named measurement (whose EDR, which version, what telemetry, what result) or explicitly marked asserted-not-measured; terminology checked against the skill's discipline section.
- Failure output: the unmeasured claim named as unmeasured, or the missing source weight stated — never an assessment that repeats the source's claims at the source's confidence.
