---
name: decision-fresh-verdict-run
description: "Get one independent verdict on one decision from a fresh, isolated agent that receives only a neutral, evidence-only brief — never the current conversation, a prior verdict, or the hoped-for answer. Use when a decision needs an unsteered second opinion: a contested call, a consequential or hard-to-reverse choice, or any point where the conversation so far may have biased the answer. The verdict is returned unsteered, with its strongest opposing case, why that case loses, what would change it, and a residual line. Not the estate's clean-room build discipline (D-456/D-457), which this skill never invokes."
disable-model-invocation: true
compatibility: Requires a host that can start a genuinely fresh, isolated agent session — no fork, continuation, or handoff carrying the current conversation.
metadata:
  domain: research-and-evaluation
---

# Fresh Verdict

An estate-native independent-verdict protocol, authored fresh from
the method reviewed in
[references/upstream-provenance.md](references/upstream-provenance.md).
No upstream text is copied; the provenance reference states the
source, its licence absence, and every adaptation change.

## What this is — and what it is not

This skill produces **one independent verdict on one decision**.
Its integrity mechanism is isolation: the deciding agent starts
with no stake in, and no sight of, the conversation that produced
the question.

It is **not** the estate's clean-room build discipline. In estate
law, "clean-room" names the D-456/D-457 parity-gated build method
— closure census, parity-or-better proven by gates, native
validation by making and playing the build. This skill builds
nothing, proves no parity, and validates nothing against reality.
Never use it, or its output, as evidence that a clean-room build
obligation has been met.

## The procedure

### 1. Frame exactly one decision

State the single decision this run will answer. Keep the
"should we do it at all" question apart from the "how would we do
it" question: a run answers the first; implementation choices are
a later, separate run. If two decisions are tangled together,
split them and run the upstream one first.

### 2. Brief from evidence only

Write a self-contained brief for the fresh agent. Admit only:

- verified facts, each checkable against a named source;
- fixed constraints the decision must respect;
- the open questions the decision turns on;
- enough direct evidence for the agent to test any summary in
  the brief against the underlying material.

Exclude opinions, prior conclusions, sentiment, the history of
the discussion, and any wording that points at a preferred
outcome. Present every live option fairly, including doing
nothing and recommending against.

**The bias-filter test (a gate, not a vibe).** Read the finished
brief as a stranger would and ask: *could a reader guess the
hoped-for answer from this brief alone?* If yes, the brief fails.
Rewrite it until the answer is no, and only then dispatch. A brief
that cannot be neutralised — because the evidence itself is
one-sided in a way that cannot be stated neutrally — is reported
as such instead of being dispatched in disguise.

### 3. Dispatch to a genuinely fresh session

Start a new agent, session, task, or lane with **no inherited
conversation**: never a fork, a continuation, or a handoff that
carries this conversation with it. Use the most capable isolated
option available, and a stronger agent where the decision is
complex, consequential, or difficult to reverse.

Every rerun also starts fresh. A previous verdict from an earlier
run of this skill is **never** part of a new run's inputs.

### 4. Instruct for independence and self-attack

The dispatch instructs the fresh agent to:

- decide independently and challenge any premise in the brief
  that the evidence does not support;
- consider options the brief may have under-weighted;
- actively look for evidence **against** the conclusion it is
  forming, not only for it;
- gather missing facts from direct sources where it can, label
  anything it could not verify as unverified, and treat
  observations as observations — not as other people's opinions
  dressed as facts;
- expect no reward for reaching any particular answer, and not
  go looking for context that would reveal what answer the
  brief's author preferred.

### 5. Require the verdict shape

The fresh agent returns exactly one of the verdicts in
[references/verdict-and-brief.md](references/verdict-and-brief.md),
with all of its required fields:

- the verdict itself, in one sentence;
- the reasons, tied to the evidence in the brief;
- the **strongest opposing case**, stated at full strength;
- **why that case loses** on this evidence;
- **what would change the verdict** — the named evidence or
  change of fact that would flip it;
- a **residual line** (see §6).

A verdict missing any field is incomplete: send it back for the
missing field, in the same fresh session, rather than filling
the gap from the steering side.

### 6. The two estate verdict rules

**INSUFFICIENT-EVIDENCE is a verdict, not a failure.** Where the
evidence in the brief cannot carry a decision — a deciding fact
is unverified, a premise cannot be checked, the options cannot
be compared on what was supplied — the fresh agent returns
**INSUFFICIENT-EVIDENCE**, naming the specific evidence that is
missing and what obtaining it would require. No run of this
skill forces a call the evidence does not support, and no
coordinator pressures a fresh agent out of an
INSUFFICIENT-EVIDENCE return. Decisiveness manufactured past the
evidence is a defect, not a virtue.

**Every verdict carries a residual line.** The returned verdict
states, in the same breath as the verdict itself, what was NOT
examined and what the verdict does not cover: material the brief
excluded, sources the agent did not check, options it did not
weigh. A verdict that reads as complete while hiding its
residuals is not returned in that shape.

### 7. Return the verdict unsteered

Relay the fresh agent's verdict as it was returned — unchanged in
substance, even when it contradicts the coordinator, the
conversation, or the person who asked. Do not soften it, append a
rebuttal disguised as part of it, or re-run the skill repeatedly
shopping for a preferred answer.

One loop-back is permitted: if the verdict plainly rests on an
unsupported assumption, correct the **brief** (never the verdict)
and rerun once from a fresh session, noting in the record that a
rerun happened and why.

## Prior verdicts and the record (Rule 13)

Isolation governs the fresh session's **inputs**, not the
**record**. Prior verdicts, and any verdict this run overturns,
stay in the record that carried them — struck through where they
are superseded, dated, and pointing at the correcting verdict —
never deleted, hidden, or rewritten as if they had not been
given. The fresh agent does not see them; the reader of the
record sees all of them, in order.

## Completion criteria

A run is complete only when all of the following hold:

- exactly one decision was framed, with should/how separated;
- the brief passed the bias-filter test before dispatch;
- the deciding session was fresh — no fork, continuation,
  handoff, or prior verdict in its inputs;
- the return carries every required field of §5, or is an
  INSUFFICIENT-EVIDENCE verdict naming the missing evidence;
- the residual line is present;
- the verdict was relayed unsteered, and the record preserves
  any prior verdict it supersedes, per the Rule-13 section above.

## Guardrails

- Preconditions: exactly one decision is framed, should and how are separated, and the brief has passed the bias-filter test before any dispatch.
- Forbidden: steering the fresh agent — no prior verdict, hoped-for answer, or conversation history in its inputs; softening or rebutting the returned verdict in the relay; re-running the skill repeatedly to shop for a preferred answer.
- Stop conditions: the brief cannot be neutralised, or a deciding fact in it is unverified — the run is reported as such instead of being dispatched in disguise, and an INSUFFICIENT-EVIDENCE return is never pressured into a call.
- Owner-escalation acts: the decision itself, and any act the verdict recommends, remain the commissioning party's; this skill produces an independent verdict, it does not execute one.

## Outputs

- Artefacts: the verdict of record — one sentence, its reasons tied to the brief's evidence, the strongest opposing case, why that case loses, what would change the verdict, and the residual line.
- Homes: the record that commissioned the run; prior verdicts it supersedes stay in that record, struck through, dated, and pointing at the correcting verdict.
- Formats: the verdict shape of references/verdict-and-brief.md, every required field present, or an INSUFFICIENT-EVIDENCE verdict naming the missing evidence.
- Verification: the completion criteria are checked one by one — one decision, bias-filter passed, fresh session, all fields present, residual line present, verdict relayed unsteered.
- Failure output: the incomplete verdict returned to the same fresh session for its missing field, named as incomplete — never completed from the steering side.
