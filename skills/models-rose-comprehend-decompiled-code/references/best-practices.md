# Best practices — local-model comprehension passes over decompiled code

The reference  for how the rose Coder-14B pass (and any
project successor) is run well. Written from the project's RE
practice and the registration record of the model itself (the authoring machine
`~/the records/`, item 16
addendum). The governing skill is `SKILL.md`; this file is the
depth behind its rules.

## 1. Prompt construction for decompiled code

Decompiled code is not source code. It carries decompiler artefacts
— `param_1`, `FUN_00401a30`, `undefined4`, dead stores, recovered
control flow that no human wrote — and the prompt must frame the
material as what it is, or the model helpfully "comprehends" the
artefacts instead of the function.

The project prompt shape (one function per request):

```
You are reading ONE decompiled function recovered from a binary.
The body is decompiler output, verbatim: placeholder names
(FUN_*, param_*, local_*), recovered types, and decompiler
artefacts are expected and are not the function's intent.

Form: {form}
Function: {current_name} @ {locator}
Signature: {signature}
Callers: {callers}
Callees: {callees}
Cross-references: {xrefs_summary}
Strings referenced: {strings}

Decompiled body:
{decompiled_c}

Propose: (1) a snake_case name for what this function does,
(2) a one-paragraph summary of its behaviour — inputs, outputs,
side effects, (3) a confidence of high, medium, or low, and
(4) the evidence list your proposal rests on. If the evidence is
thin or the body misleads, confidence is low and the evidence
says why. Reply with exactly one JSON object, no Markdown code
fence:
{"locator": ..., "proposed_name": ..., "behaviour_summary": ...,
 "confidence": ..., "evidence": [...], "basis": [...]}
```

The **no Markdown code fence** line is in the base prompt, not
only in the retry (): on title work the model fence-wrapped
its first reply on effectively every call, which made the
contract's one-stricter-retry path the main path and doubled the
serving cost of every proposal. The retry is reserved for
genuine malformation.

### Source-form variant ()

When the envelope's `form` is `source`, the material is the
title's original source — hand-written, real names, real types,
comments — and the decompiled framing above is false for it.
The variant prompt:

```
You are reading ONE function from a program's original source,
recovered with the title. The body is the author's own code,
verbatim, with its real names and comments.

Form: source
Function: {current_name} @ {locator}
Signature: {signature}
Callers: {callers}
Callees: {callees}
Cross-references: {xrefs_summary}
Strings referenced: {strings}

Source body:
{decompiled_c}

Propose: (1) a name assessment — the function already has its
author's name; state whether that name says what the body does
(yes, or no with the reason), (2) a one-paragraph summary of
its behaviour — inputs, outputs, side effects, (3) a
confidence of high, medium, or low, and (4) the evidence list
your assessment rests on. Reply with exactly one JSON object,
no Markdown code fence:
{"locator": ..., "name_assessment": {"name": ...,
 "states_what_the_body_does": true|false, "reason": ...},
 "behaviour_summary": ..., "confidence": ...,
 "evidence": [...], "basis": [...]}
```

Everything else in this reference — verbatim material, context
as labelled evidence, one function per request, temperature 0 —
applies unchanged. The calibration difference for real names is
§3's form clause.

Construction rules:

- **Verbatim material.** The body goes in exactly as the read
  skill returned it. Renaming a variable "to help the model"
  inserts the task's guess into the evidence and contaminates
  both the proposal and its later verification.
- **Context is evidence, labelled as such.** Callers, callees,
  xrefs, and strings ride in their own fields, never pasted into
  the body. The model's `basis` field must name which inputs the
  proposal actually rests on, so the verifier can weigh it: a
  name that rests on a distinctive string is a different claim
  from a name that rests on the body's own logic.
- **One function per request.** Batching several functions into
  one prompt cross-contaminates context (the model borrows a
  neighbour's strings to explain this body) and destroys the
  per-function audit trail.
- **Temperature 0, always.** This is a measurement instrument,
  not a collaborator; the same input should give the same
  proposal.
- **Ask for the confidence and the evidence in the same breath
  as the name.** A name without its evidence cannot be verified
  efficiently and will be treated as low-confidence regardless of
  the label it carries.

## 2. Context budgeting — the num_ctx bound and the chunking law

The model's context is a hard physical budget, and on this project
it is also a safety boundary:

- **Every request bounds `num_ctx` at 8192.** The unbounded
  default OOM-killed the workstation at this model's registration: rose's
  VRAM-summed default context (262144) let the runner allocate
  131072 × 4 slots, peaking at 54.8 GB RAM / 16.1 GB swap before
  the kernel killed the unit. The bound is not a tuning knob; it
  is the cure for a recorded incident, and it is cheap: at 8192
  the model loads comfortably on the A6000.
- **Prompt budget ≈ 6,000 tokens (~24,000 chars at chars/4).**
  The remainder of the 8192 window is the reply's headroom. A
  comprehension reply is short; if the prompt needs the whole
  window, the function is over budget by definition.
- **Reply bound: `num_predict: 512` on every request ().**
  A comprehension reply is a name, a paragraph, and a short
  evidence list; 512 tokens is generous for it. An unbounded
  reply is a defect, not thoroughness: observed on title work,
  one unbounded call generated for minutes (killed at the
  driver's timeout) and typical unbounded replies ran ~65 s,
  which makes batch runs over hundreds of functions
  impractical.
- **Chunking law.** Over-budget functions split at basic-block
  group boundaries — never mid-block, never by line count. Each
  chunk is a separate request carrying its chunk marker; the
  merged proposal is labelled chunked and its confidence is
  capped at **medium**, because no single request saw the whole
  control flow. If a single basic block exceeds the budget, or
  the split would sever the loop/branch structure the
  comprehension depends on, the function is **skipped with the
  named reason `SKIPPED-OVERSIZE`**. **Source-form branch
  ():** a source body has no basic blocks a task can cut
  mechanically; split instead at nested-function / top-level
  statement-group boundaries, parts in sequence with part
  markers (chunked label, medium cap, as above). A source body
  with no such seams is skipped with `SKIPPED-OVERSIZE` and the
  record says so — never cut by line count.
- **Silent truncation is the one unforgivable shortcut.** It
  converts an over-budget function into a fluent proposal about
  a partial body, with no marker that anything is missing. Every
  other failure mode of this pass is recoverable; that one
  poisons the record.

## 3. Confidence calibration

Confidence is a claim about the evidence, not about the model's
fluency. The rubric:

- **High** — the body's logic, the signature, and at least one
  independent context signal (a named caller or callee, an
  import, a distinctive string, a data xref) all point at the
  same behaviour, and no signal contradicts it. High means: a
  verifier should expect to confirm this quickly.
- **Medium** — the body supports the proposal but context is
  thin (all-placeholder callers, no strings), or the proposal
  rests on one signal class, or the function was chunked.
  Medium means: plausible map entry, verify before any use.
- **Low** — the evidence is thin, ambiguous, or contradictory:
  generic bodies (thunks, trampolines, setter/getter shells),
  names or strings that contradict the code, bodies dominated by
  decompiler artefacts, or two behaviours the evidence cannot
  separate. **Low is a correct and useful answer** — it routes
  the function to full pass analysis, which is the pass working
  as designed.

**Form clause — real names are not evidence ().** The
independence test above assumes the name is a signal separate
from the body. That holds for decompiled-native material
(`FUN_*` placeholders, leftover symbols). When the envelope's
`current_name` is a real name (managed or source form), it is
**not evidence** — the name is the answer the author already
gave, and the model anchors on it. On such material, confidence
is judged on body + context signals only, and **trivial bodies
are low by rule**: single-expression getters/setters,
forwarders, and property shells are low regardless of how good
the name is. (Observed on the Maji run: 40 high / 1 medium /
0 low across the first 41 proposals, including one-line getters
this rubric caps at low; the one medium was the run's most
genuinely inferential body — the calibration that did occur
tracked body complexity, not evidence independence. On
OpenSprite's source-form run the model returned 91/91 high.)

Calibration failure modes to name when they appear in grading:
confidence inflation (high on a generic body), string capture
(the proposal parrots a misleading string the code never uses),
neighbour borrowing (chunked or batched context leaking into
a body's explanation), and name anchoring (high confidence on
real-named material resting on the name itself, ).

## 4. Proposal vs finding — the discipline

The pass produces **proposals**. A finding is a statement the
project stands behind because a task verified it against primary
evidence. The distance between the two is the whole design:

- A proposal enters the task record labelled `"status":
  "proposal"`, with its confidence and evidence attached.
- Verification is a separate act with separate evidence: the
  p-code, the xref listing, the instruction bytes — read through
  the fathom skills — either confirm the proposal's mechanism or
  refute it. Only then may the author/annotate skills write a
  name, prototype, or comment into the program, and the
  write-back cites the verification, never the model.
- **Managed branch ().** For ILSpy material the p-code /
  xref / instruction chain does not exist. The evidence of
  record is the verbatim decompiled body plus the type's
  sibling methods — the only evidence there is. Verification
  against it is full verification for managed material, not a
  lesser substitute.
- **Direction check ().** On snapshot/restore,
  serialise/deserialise, and read/write pairs, verify the
  direction of every copy explicitly. This model's recurring
  substantive error on real title material was the
  **copy-direction reversal**: it states the pair's purpose
  correctly and reverses which side is source (3 instances in
  one type: an apply-from-blob, an apply, and a restore-accum
  method, each corrected at verification). A pair proposal that
  does not state its copy directions has not been verified.
- **Bulk application is refused**, categorically. Verification is
  per-function because errors are per-function; a batch of fifty
  high-confidence proposals still contains the two that are
  wrong, and applying them wholesale writes the errors into the
  program where later work will trust them.
- Refuted proposals are kept in the record as refuted. They are
  the pass's error signal and the grading programme's raw
  material; deleting them manufactures a false accuracy rate.

## 5. When the pass is forbidden

- **Keeper-critical functions.** Any function a title's closure
  turns on — entry flow, save/licence/DRM paths, the mechanism a
  clean-room build must reproduce — is analysed by the task from
  primary evidence, first and only. A model proposal may not
  seed, frame, or shortcut that analysis: anchoring is a real
  effect, and the closure's standard is the task's own reading.
  The class is found by **mechanism test, not type list**
  (): a function is keeper-critical if it defines bytes other
  code must match (serialisers, checksums, seeded RNG cores,
  compression/encoding of persisted or shared artefacts) or
  implements an exact-match integrity check — wherever it sits.
  Format-defining methods hide in ordinary types; a scoped list
  under-excludes. One discovered only after it was run is
  **quarantined**: recorded, marked `EXCLUDED-KEEPER-CRITICAL`,
  never carried as comprehension.
- **Closure-census evidence.** A closure census reconciles
  artefact classes to dispositions on verified analysis. Pass
  output is none of that; citing it in a census is a category
  error regardless of confidence.
- **Pre-gate use.** Until the intake record shows EVALS PASS,
  the pass runs on fixtures for grading only — never on real
  title material (SKILL.md §Gate state).
- **Any request to raise the num_ctx bound, batch functions into
  one prompt, or truncate an over-budget body** — each is a
  named defect under §2, not a judgement call.
