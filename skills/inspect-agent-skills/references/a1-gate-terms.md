# A1 gate terms — excerpt of record

Source: STANDARDS §4.1, Amendment A1 (2026-12-19), hatch
`~/workspace/skill-evals-20261219/STANDARDS.md`. This file excerpts the
terms that govern the scan step of `inspect-agent-skills`; the
STANDARDS text itself is the authority if any wording here diverges.

## The gate

- NVIDIA's SkillSpector (Apache-2.0) is **named as the project's
  Tier-1 scanner gate**, verified from its own README at commit
  `c41a67a`.
- The scanner has two stages and **never executes the scanned skill**:
  static pattern, AST, YARA, and taint analysis with OSV.dev
  vulnerability lookups, plus an optional LLM stage that can raise
  confidence and explain but **never lowers or removes a deterministic
  finding**.

## Pin discipline

- The scanner is pinned by **version and commit** — its README warns
  that several Git revisions report the same package version, so a
  version string alone does not identify the scanner that ran.
- A scan counts for this skill only when it comes from a pinned
  install recorded in the project toolchain of record. A
  `skillspector` binary that merely happens to be on PATH is not a
  pinned install; its presence does not move a review into State A.
- Installing and pinning the scanner and recording the first run is a
  separate, named capability act. A review never performs it as a
  side effect.

## Findings discipline

- Findings are recorded **by rule ID, with the run's completeness
  flags** — not as a bare score.
- A non-zero scan exit leaves the static line **incomplete**; any
  partial report is inspected, the manual line continues, and the
  report records the incompleteness.

## Scanning is not signature verification

- Scanning and signature verification are **separate gates**:
  SkillSpector verifies no signatures, certificate chains, or signer
  identity, and a clean scan is not a verification (STANDARDS §2.3).
- A report produced by this skill must never present a clean scan as
  evidence that a skill is signed, or a signature as evidence that a
  skill scanned clean.

## Default route for private and health-data skills

- **`--no-llm` with an offline OSV snapshot.** The scanner's live
  lookups send dependency names and versions to OSV.dev, and its LLM
  mode sends eligible file contents to the configured provider;
  neither leaves the project by default for those skill classes.

## The checklist alongside

- Alongside the scanner, Anthropic's enterprise risk-indicator table
  is the human checklist of record for Tier 1 review, including its
  combined-capability escalation rule (file-read plus network access
  in one skill escalates its tier).
