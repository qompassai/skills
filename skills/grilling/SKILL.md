---
name: grilling
description: Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.
metadata:
  domain: research-and-evaluation
---

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, every fact looked up, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

## Guardrails

- Preconditions: the user wants their thinking stress-tested, or uses a 'grill' trigger phrase; the subject is a plan, decision, or idea — not a factual question, which is answered directly.
- Forbidden: asking the user for a fact the environment can answer (look it up, via a sub-agent with a fresh context where needed); asking a question whose prerequisites are still open in the same round; acting on the plan before the user confirms a shared understanding.
- Stop conditions: the frontier is empty — every branch visited, every fact looked up, nothing silently assumed — or the user ends the session; an unfinished tree is reported as unfinished, never as settled.
- user-escalation: the decisions are the user's: each is put to them with a recommended answer, and their answer, not the recommendation, settles it.

## Outputs

- Artefacts: the worked design tree — rounds of numbered frontier questions with recommended answers, the user's answers settling each decision, and the recomputed frontier after each round.
- Homes: the conversation in which the interview runs; facts are looked up in the environment, decisions are recorded in the round that settled them.
- Formats: the round format shown in this skill — each question numbered, titled, and followed by its recommended answer, worded so "yes" accepts it.
- Verification: the session ends only when the frontier is empty — every branch visited, every fact looked up, nothing silently assumed — and the user confirms the shared understanding.
- Failure output: the open frontier, named question by question — never a partial tree presented as a settled design.
