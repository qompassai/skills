---
name: models-benchmark-measure-performance
description: Benchmark LLM serving performance with token counts cross-validated between the load harness and the server, fixed session discipline, and no comparisons across sessions. Use for throughput/latency claims about Clef or any project-served model, especially when two tools' numbers disagree.
metadata:
  domain: research-and-evaluation
---

<!-- Provenance: adapted from NVIDIA skill `edge-llm-benchmark-performance` (github.com/NVIDIA/skills @ 1c25de31e8c7b7beadace9a26f6d733c0cb90b43); per-skill licence not visible in the portion reviewed — repo-level Apache-2.0 (code) / CC-BY-4.0 (docs) applies. AIPerf method re-authored tool-agnostically; the source skill's venv/pip bootstrap is not carried over (package acts go through project intake). -->

# Performance benchmarking with cross-checked tokens

## The cross-validation rule

Tokens-per-second is only as honest as the token count. For every benchmark cell, reconcile the harness's token count against the server's own accounting (usage fields, server logs). If the two disagree beyond a stated tolerance, the cell is invalid — publish the disagreement, not an average. Most "impossibly fast" results are counting artefacts (streamed tokens double-counted, prompt tokens included/excluded inconsistently, cached prefixes invisible to one side).

## Session discipline

- A benchmark session is one server process, one configuration, one environment state. Numbers from different sessions are never compared as if they were one experiment — restart effects, cache warmth, and co-tenancy differ.
- Within a session: warm-up cells first (discarded by rule), then measured cells in a fixed order; interleave A/B configurations inside the session when comparing, so drift hits both arms.
- Record the environment in the result file: card, driver, device-order rule, co-running workloads (on the workstation: broker state), server build hash.

## Reporting

Per cell: request count, concurrency, input/output token distributions (from the cross-checked count), TTFT and inter-token latency as percentiles, throughput as a range across repeats. Any cell failing cross-validation is listed as invalid with its discrepancy — an honest invalid cell is worth more than a clean-looking wrong one.

## Guardrails

- Preconditions: one server process, one configuration, one environment state — the session is defined before the first measured cell, and warm-up cells are discarded by rule.
- Forbidden: comparing numbers across sessions as if they were one experiment; publishing an average where the harness and server token counts disagree beyond tolerance — the cell is invalid and the disagreement is published; reporting a throughput figure from an unreconciled token count.
- Stop conditions: a cell fails token cross-validation — it is listed invalid with its discrepancy and no claim rests on it.
- user-escalation: none in the ordinary run — a capacity or serving decision the numbers feed is the commissioning task's ruling, taken on the reported ranges.

## Outputs

- Artefacts: the per-cell benchmark results — request count, concurrency, input/output token distributions from the cross-checked count, TTFT and inter-token latency as percentiles, throughput as a range across repeats — with the environment record (card, driver, device-order rule, co-running workloads, server build hash).
- Homes: the result file named by the commissioning task's benchmark record; raw traces stay with the summaries they produced.
- Formats: per-cell structured results; any cell failing token cross-validation is listed as invalid with its discrepancy stated.
- Verification: every cell's token count is reconciled between the load harness and the server's own accounting within the stated tolerance before any number from that cell is reported.
- Failure output: the invalid cell with its two disagreeing counts — never an average of the disagreement, and never a cross-session comparison presented as one experiment.