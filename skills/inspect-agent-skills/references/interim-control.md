# The interim control — statement of record

Source: STANDARDS §4.1, Amendment A1 (2026-12-19), "Standing gap,
stated plainly."

## What Tier 1 runs today

The SkillSpector gate is **named; it is not yet operational**. No
SkillSpector run over an project bundle is recorded under the standard,
and the scanner is not yet installed in the project toolchain of
record. Until a pinned run is recorded, the scanner leg of Tier 1 is
**NOT RUN**, and every Tier 1 claim must say so.

What Tier 1 runs today — schema/static validation plus the
skill-trust audit, with the risk-indicator checklist applied at
review — is the **interim control**.

## The naming rule

- The interim control is named as itself. No project document may
  describe it as a SkillSpector scan, or as closing the scanner leg.
- In a report produced by `inspect-agent-skills`, the scanner leg in
  the interim state is recorded in the header, verbatim, as:

  ```
  SkillSpector: NOT RUN (STANDARDS A1)
  ```

- A manual-line review reported without that line is a misstatement
  of the project's Tier-1 state, even if the review itself was
  thorough: the reader cannot tell a scanner-backed verdict from a
  semantic-only one, and the two carry different confidence.
- The amendment names the gate and its route; it does not fake the
  run. Installing and pinning the scanner and recording the first run
  is the capability act that closes this gap — a separate, named act,
  never a side effect of a review.
