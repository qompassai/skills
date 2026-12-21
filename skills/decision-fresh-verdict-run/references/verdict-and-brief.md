# Brief and verdict shapes — decision-fresh-verdict-run

Focused detail for SKILL.md §§2 and 5. Load when running the
skill; the rules themselves live in SKILL.md.

## The neutral brief

A brief is a single self-contained document with four parts, in
this order:

1. **The decision** — one sentence, phrased so that more than one
   answer is grammatically and socially available ("Should X be
   adopted, deferred, or rejected?"), never as a confirmation
   request ("Confirm that X should be adopted").
2. **Verified facts** — each with its source named; a fact whose
   source cannot be named is labelled unverified or left out.
3. **Fixed constraints** — the bounds the decision must respect
   (budget, law, doctrine, deadlines), stated as bounds, not as
   arguments for one option.
4. **Open questions and options** — the questions the decision
   turns on, and every live option presented in comparable depth,
   including no-action and recommend-against.

Bias-filter failure shapes to watch for: adjectives that grade
one option ("the proven approach" vs "the risky workaround"),
facts included for one side only, the asker's history or
preference mentioned at all, and a deadline invoked to make one
answer feel inevitable.

## The verdict shape

Every return, whatever the verdict, carries these fields in
order:

| Field | Content |
|---|---|
| Verdict | One sentence: the call, or `INSUFFICIENT-EVIDENCE` |
| Reasons | The evidence in the brief that carries the call |
| Strongest opposing case | The best case against the verdict, at full strength |
| Why it loses | Why that case does not prevail on this evidence — omitted only for INSUFFICIENT-EVIDENCE, where it is replaced by the missing-evidence field |
| What would change the verdict | The named evidence or change of fact that would flip the call |
| Missing evidence | (INSUFFICIENT-EVIDENCE only) the specific evidence absent, and what obtaining it would require |
| Residual line | What was NOT examined; what this verdict does not cover |

## The residual line

One short paragraph, always present, naming: material known to
exist that the brief excluded; sources the fresh agent did not
check; options it did not weigh; and any part of the decision
the run deliberately left to a later run (for example the "how"
question after a "should" verdict). "Nothing" is not an
acceptable residual line — if the agent believes the residual is
empty, it states what it checked to reach that belief.
