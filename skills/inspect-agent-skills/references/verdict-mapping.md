# Verdict mapping — upstream to project

Upstream `skill-inspector` closes with an install-decision vocabulary:
`APPROVE` / `CAUTION` / `REJECT`. The project's intake verdicts are a
different, fixed set — **ADAPT / ADOPT-VERBATIM / REFERENCE / REJECT** —
with a fixed review format. The project version replaces the vocabulary;
it does not import a second one. Reports produced by
`inspect-agent-skills` use only the project labels.

## Mapping

| Upstream | Project | When |
|---|---|---|
| `APPROVE` | `ADOPT-VERBATIM` | No HIGH or CRITICAL findings, no unexplained sensitive behaviour, source matches the stated purpose, and any runtime-generated instruction text was reconstructed statically or reviewed as a supplied rendered artefact. |
| `CAUTION` (sensitive but documented, necessary, bounded, controllable) | `ADAPT` when the concern is an project clash adaptation can cure (vocabulary, posture, pinning, path, egress); `REFERENCE` when the skill is evidence worth keeping but not landing | Judge by what the concern *is*, not by its severity alone: a curable clash adapts; an incurable or out-of-scope one references. |
| `CAUTION` (runtime-generated instruction text unobtainable within the operating rules) | `REFERENCE`, with the uncovered text named in the report | The verdict does not cover text the review never saw; that gap is stated, not absorbed into a landing verdict. |
| `REJECT` | `REJECT` | Malicious or deceptive behaviour, unexplained HIGH or CRITICAL findings, hidden prompt injection, credential theft, unknown exfiltration, obfuscated execution, persistence, or a clear mismatch between description and behaviour. |

## Notes

- `REJECT` is the only label the two vocabularies share, and it means
  the same thing in both.
- There is no project equivalent of a bare `APPROVE`: an project landing
  is always either verbatim (`ADOPT-VERBATIM`) or changed (`ADAPT`),
  and the report names which, with the changes listed for `ADAPT`.
- A scanner score never selects the verdict by itself (SKILL.md
  § Score Interpretation): the score is risk posture; the verdict
  follows the evidence and the semantic review.
- In State B (scanner NOT RUN), the verdict still uses the project
  labels, rests on the semantic line alone, and the report carries
  the NOT RUN header line so the verdict's basis is not misread.
