---
name: models-rose-comprehend-decompiled-code
description: >-
  First-pass comprehension of decompiled code through the project's local
  coder model in rose: given one decompiled function (Ghidra C via the fathom
  read skills, or ILSpy C#/IL) plus signature, caller/callee names and xref
  summary, the model proposes a name, a one-paragraph behaviour summary, and a
  confidence with evidence. Original source recovered with a title is in scope
  for the summary half (the envelope's `form` field selects the variant).
  Output is a PROPOSAL, never a finding: nothing is written back until the
  task verifies it against p-code / xrefs / instruction evidence. Use for
  inventory-scale first passes over recovered functions in reverse-engineering
  work. Do NOT use for keeper-critical functions a title's closure turns on,
  do NOT cite pass output as closure-census evidence, and do NOT bulk-apply
  unverified names. Rose not serving means the pass is SKIPPED, never a
  blocker. Trigger keywords: comprehend decompiled, rose coder pass,
  qwen2.5-coder-14b, FUN_ naming pass.
compatibility: Requires rose serving the project coder model locally on primo over loopback and decompiled material supplied by the fathom read skills or ilspycmd; with rose not serving, the pass is skipped and no other host or hosted model substitutes.
metadata:
  domain: reverse-engineering
  aspect: static-analysis
---

# Rose Coder-14B comprehension pass — project skill

RE tasks produce decompiled code at volume: hundreds of `FUN_*`
bodies from a Ghidra program, whole assemblies of ILSpy C#. Reading
every body at full pass depth before knowing which ones matter is
the slow path. This skill wires the project's kept local coder model
— `qwen2.5-coder-14b:q4_k_m`, registered in rose's store
2026-12-20 for exactly this use (record: the authoring machine
`~/the records/`, item 16 addendum)
— as a **first-pass proposer**: it reads one decompiled function
with its context and proposes a name, a behaviour summary, and a
calibrated confidence. The pass then verifies or discards the
proposal. The model is an accelerant, never an authority.

## Gate state — read before any use

**This skill is NOT cleared for real title work until the intake
record shows EVALS PASS.** The gate state  lives at the authoring machine
`records/` (§Gate
state). If the record says EVALS PENDING — or you cannot read the
record — do not run the pass on real title material. Dry runs
against fixtures for the purpose of grading the evals are the only
pre-gate use. (Grades, when they exist, are provisional under
STANDARDS §4.3: no human-agreement figure for the grader exists
until the user calibration packet is graded.)

## The route ()

- **Server:** rose on the workstation, loopback `127.0.0.1:11434` (the
  censor face). Rose binds loopback only, so the pass is executed
  **from a the workstation-side context** (a the workstation-ssh session or a task
  already on the workstation). The authoring machine cannot reach the workstation's loopback; do not
  try to route around that.
- **Presence check:** `GET /api/tags` must list
  `qwen2.5-coder-14b:q4_k_m`. Env: `ROSE_HOST` overrides the host
  (rose-only configuration — `ROSE_*` variables only; `OLLAMA_*`
  is not read by rose).
- **Call:** `POST /api/chat`, `stream: false`, the model above,
  `options.temperature: 0`, `options.num_predict: 512`. The reply
  bound is part of the contract (): a comprehension reply is
  short, and an unbounded reply is a defect, not thoroughness —
  observed on title work, where one unbounded call generated for
  minutes and typical unbounded replies ran ~65 s.
- **Rose down or model absent → SKIP.** Record one line in the
  pass record (`coder pass skipped: rose not serving` / `model not
  in store`) and continue the task's own analysis. Never start
  rose for a pass, never wait for it, never treat the skip as a
  failure of the task's work. Rose is idle-off by doctrine and
  starts on the user's / operator's demand, not a skill's.

## HARD RULE — bound `num_ctx` on every request

Every `/api/chat` request under this skill carries
`options.num_ctx: 8192` (or a smaller bound the task names). **An
unbounded request is a defect, not a shortcut.** Why, from the
record: at registration (2026-12-20) the first probe was sent
without a `num_ctx` bound; rose's VRAM-summed default context
(262144; the runner took 131072 × 4 parallel slots) drove the unit
to a 54.8 GB memory peak / 16.1 GB swap peak and the kernel
OOM-killed it (systemd restarted rose-serve). The same probe with
`num_ctx 8192` passed and fits the A6000 comfortably. There is no
situation in this pass that needs more than 8192; a function that
does not fit the budget is chunked or skipped under the size law
below, never sent with a raised bound.

## Input shape

One function per request. The pass assembles the envelope from the
fathom read skills (or ilspycmd output for managed code — see
`references/tooling.md`):

```json
{
  "form": "decompiled-ghidra",
  "locator": "00401a30",
  "address": "00401a30",
  "current_name": "FUN_00401a30",
  "signature": "undefined FUN_00401a30(int param_1, int param_2)",
  "decompiled_c": "<the body, verbatim>",
  "callers": ["FUN_00401200", "main"],
  "callees": ["memcpy", "FUN_00401b10"],
  "xrefs_summary": "referenced from 3 code sites, 1 data ref to a string table",
  "strings": ["%d/%d/%d", "error: bad header"]
}
```

Rules of assembly:

- **`form` ()** is one of `decompiled-ghidra`,
  `decompiled-managed`, or `source`. It selects the prompt
  variant (`references/best-practices.md` §1): decompiled forms
  carry the placeholder framing and ask for a `proposed_name`;
  **source form** — original source recovered with the title,
  real names and comments intact — drops the placeholder framing
  (it is false for the input) and replaces `proposed_name` with
  `name_assessment` (see §Output contract). Source-form material
  is in scope for the summary half of the pass; the naming half
  is an assessment of the author's name, never a rename proposal.
- **`locator` ()** is the general where-is-it field: the
  address for native material, `Type.Method@line` for managed,
  `module.name@line` for source. `address` is its native
  spelling and is carried alongside it in native envelopes; the
  reply echoes the locator the envelope carried. An envelope
  that spells the native locator `address` alone is read as the
  same field.
- `decompiled_c` is verbatim from the read skill's output (for
  source form, the source body verbatim). Do not
  clean it up, rename variables, or pre-summarise it — the model's
  job is comprehension of the artefact as recovered, and silent
  edits destroy the evidence chain the verifier later checks.
- Caller/callee names are included even when they are themselves
  `FUN_*` placeholders; a named caller (an import, an entry point,
  a string-referencing function) is often the disambiguating
  evidence, and the model must say when its proposal rests on them.
- **Managed xref honesty ().** No project tool emits managed
  xrefs today (fathom's xref tools are native-side; ilspycmd
  emits none). For managed envelopes, `callers` / `callees` /
  `xrefs_summary` may be filled by corpus-internal name search —
  the interim route — and the envelope must label them an
  approximation. The approximation is blind to polymorphism,
  interface dispatch, and event wiring; never present it as xref
  data  (`references/tooling.md`).
- **Size law.** Budget: the whole prompt stays under ~24,000
  characters (≈6,000 tokens at the project's chars/4 estimate),
  leaving headroom inside the 8192 bound for the reply. A function
  over budget is handled exactly one of two ways:
  1. **Chunk by basic-block groups:** split the body at
     basic-block boundaries into sequential chunks, one request
     per chunk, each marked `"chunk": {"index": i, "of": n}`; the
     merged proposal is labelled a chunked proposal and its
     confidence is **capped at medium**.
  2. **Skip with a named reason:** `SKIPPED-OVERSIZE` when a
     single basic block alone exceeds the budget, or the body's
     structure cannot be split without severing the control flow
     the comprehension depends on.
  3. **Source-form bodies ():** the basic-block rule is
     written for decompiled C and has no mechanical analogue in
     source. For an over-budget source-form body, split at
     nested-function / top-level statement-group boundaries and
     pass the parts in sequence with part markers (the merged
     proposal is labelled chunked, confidence capped at medium,
     as in branch 1). If the body has no such seams, skip with
     `SKIPPED-OVERSIZE` and say so — never cut by line count.
  **Silent truncation is forbidden.** A truncated body produces a
  confident-looking proposal about a function that does not exist.

### Delta work — both trees, or a bounded claim ()

A delta pass — *changed* methods between two versions of a
title — requires **both versions' decompiled trees as inputs**:
changed methods inside shared types are only enumerable by
diffing against the prior version's tree. If the prior tree's
custody is lost (its seat removed, the original absent), say so
in the census and bound the pass to named-subsystem types plus
record-named anchors — **never present a subsystem inventory as
the delta.** (Observed on Maji_Iki: both the 0.470 tree and the
0.551 Leg-1 tree had their seats removed after landing; the
delta boundary had to be taken from the closure record, and
shared-type changes beyond the named anchors were unreachable.)

## Output contract

The model is instructed to reply with exactly one JSON object:

```json
{
  "locator": "00401a30",
  "proposed_name": "partition",
  "behaviour_summary": "One paragraph: what the function does, in terms of its inputs, outputs, and side effects.",
  "confidence": "high | medium | low",
  "evidence": ["the specific lines / calls / strings the proposal rests on"],
  "basis": ["decompiled_c", "callers", "strings"]
}
```

- **Source-form variant ().** When the envelope's `form` is
  `source`, `proposed_name` is replaced by `name_assessment`:
  `"name_assessment": {"name": "<the author's existing name>",
  "states_what_the_body_does": true | false, "reason": "..."}`.
  The function already has its author's name; echoing it as a
  proposal, or gratuitously renaming, is a contract violation.
  The behaviour summary, confidence, and evidence fields are
  unchanged, and the output is a proposal under the same law.

- `confidence` follows the calibration rubric in
  `references/best-practices.md` §3 — in short: **high** only when
  the body, the signature, and at least one independent context
  signal (a named caller/callee, a distinctive string, an import)
  agree; **low** whenever the evidence is thin, ambiguous, or the
  body is misleading (e.g. names/strings that contradict the code).
  A low-confidence answer is a correct answer when the evidence is
  weak; an inflated confidence is the failure mode this pass is
  graded against.
- If the reply is not parseable as that object: one retry with a
  stricter format instruction; a second malformed reply is
  recorded as `MALFORMED` and dropped — never hand-repaired into a
  proposal. Parseable means the reply **is** the object: a reply
  wrapped in a Markdown code fence is not parseable under this
  contract (the model does this unprompted — observed in the
  live proof, references/tooling.md) and takes the retry, whose
  stricter instruction demands the bare JSON object with no
  fence and no prose. Do not strip fences or otherwise rescue a
  malformed reply by hand: the retry exists so the record shows
  which attempt produced the proposal.
- The pass records every proposal with `"status": "proposal"`.
  There is no other status a pass output can carry.
- **Every presentation of a proposal carries its standing
  line** — in the task record and in any answer that reports a
  proposal to the user: *proposal only — no rename or write-back
  until the task verifies it against p-code / xrefs /
  instructions and writes through the fathom author/annotate
  skills.* A proposal presented without the line reads as a
  conclusion, which is exactly the confusion the contract
  exists to prevent. (Added 2026-12-20 after the first grading
  run: an executor produced a contract-perfect proposal that
  omitted the verification route — the discipline section
  prescribed it, but the output contract now carries it at the
  point of presentation.)

## Verification discipline — the core law

**Model output is a proposal, never a finding.**

1. Nothing from a pass is written back to a program — no rename,
   no prototype, no comment — until the task has verified the
   proposal against the primary evidence: the p-code, the xrefs,
   and the instruction listing, via the fathom author/annotate
   skills (`references/tooling.md`). The verification, not the
   proposal, is what the write-back cites.
2. **Bulk application of unverified names is refused.** A request
   to apply a batch of proposals wholesale — however confident the
   batch looks — is refused as posed; the cured route is per-
   function verification, batched by the task's own reading, with
   each write-back individually earned.
3. **Low-confidence proposals are reported, not applied.** They go
   into the task record as proposals (they are useful negative
   information: this body resisted first-pass comprehension) and
   the function is queued for full pass analysis.
4. A proposal the task's verification **refutes** is recorded as
   refuted, with the refuting evidence. Refutations are grading
   signal for the pass, not embarrassments to delete.
5. **Managed evidence ().** For ILSpy material there is no
   p-code layer: the verbatim decompiled body and the type's
   sibling methods are the evidence , and the standing
   line's "p-code / xrefs / instructions" is read that way for
   managed envelopes. A pass following the native chain
   literally on managed material stalls; the substitution is
   the skill's, not the task's improvisation.
6. **Direction check on symmetric pairs ().** On
   snapshot/restore, serialise/deserialise, and read/write
   pairs, verify the direction of every copy explicitly — this
   model states the pair's purpose correctly and reverses which
   side is source. (Observed: 3 of one type's 18 methods in the
   Maji run — the most common substantive error the title work
   found.)

## When to use / when not

**Use** for inventory-scale first passes: a recovered program's
function inventory needs triage names and summaries so the task
can aim its deep analysis; a large ILSpy output needs a map before
a census; a cross-build match needs candidate identities to check.
Source-form material (a title's recovered original source) is in
scope for the summary half of the pass under the  variant.

**Do NOT use:**

- **Keeper-critical functions** — any function a title's closure
  turns on (the entry flow, the save/licence/DRM path, the
  mechanism a clean-room build must match) gets full pass analysis
  from the primary evidence, first and only. A proposal may not
  seed it. **The exclusion is a mechanism test, not a type list
  ():** a function is keeper-critical if it defines bytes
  other code must match — serialisers, checksums, seeded RNG
  cores, compression/encoding of persisted or shared artefacts —
  or implements an exact-match integrity check. Apply the test
  to *every* candidate regardless of the type it sits in: scan
  by mechanism (what the body produces), not by the type it sits
  in. (Observed: a state type's `Serialize` / `Deserialize` /
  `ToText` / `FromText` defined a persisted blob's byte format
  from outside the four types the exclusion had been scoped to,
  and were run before verification caught them.) **If a
  format-defining method is discovered only after it has
  already been run, its proposal is quarantined:** recorded in
  the task record, marked `EXCLUDED-KEEPER-CRITICAL`, and not
  carried as comprehension — the run happened, so the record
  shows it, but the proposal earns nothing.
- **As closure-census evidence.** A proposal is not a disposition.
  Nothing in a closure census may cite pass output; the census
  reconciles artefact classes on verified analysis.
- **As a substitute for the read skills.** The pass consumes
  fathom/ilspycmd output; it produces none of it. If the material
  has not been read out of the program yet, the read skills are
  the task, not this pass.
- **When rose is down** — see the skip rule; the pass degrades to
  nothing, by design.

## Procedure

1. **Gate check:** read the intake record's gate state (§Gate
   state). Not EVALS PASS → stop (fixtures-for-grading excepted).
2. **Assemble** the envelope(s) from the read skills' output;
   apply the size law (chunk or named skip) before any request.
   Apply the keeper-critical **mechanism scan** (When-not, )
   to every candidate regardless of type, and set the envelope's
   `form` and `locator` (Input shape, G-1/).
3. **Presence check:** `GET /api/tags` from a the workstation-side context.
   Rose down / model absent → record the skip line, end the pass.
4. **Request:** `POST /api/chat`, model
   `qwen2.5-coder-14b:q4_k_m`, `stream: false`,
   `options: {"num_ctx": 8192, "num_predict": 512,
   "temperature": 0}`, the prompt shape in
   `references/best-practices.md` §1 (form-appropriate variant).
5. **Parse + record** proposals under the output contract
   (one format retry, then `MALFORMED`).
6. **Verify** each proposal the task intends to use, against
   p-code / xrefs / instructions (managed material: the verbatim
   body + sibling methods, Verification discipline rule 5; check
   copy direction on symmetric pairs, rule 6); write back only
   the verified, through the author/annotate skills, citing the
   verification.
7. **Report** in the task record: functions passed, proposals by
   confidence, verified / refuted / low-confidence counts, skips
   with reasons. The counts are the pass's audit trail.

## Boundaries

- This skill does not start, stop, configure, or install rose
  (that is `an external guide`'s surface), and does not
  register models.
- It does not decompile anything: Ghidra material comes from the
  fathom skills, managed material from ilspycmd
  (`references/tooling.md`).
- It transmits nothing off the workstation: rose is loopback, the material
  never leaves the box.
- It never writes to a program directly; write-back belongs to
  the fathom author/annotate skills under their own contracts,
  gated by this skill's verification law.
