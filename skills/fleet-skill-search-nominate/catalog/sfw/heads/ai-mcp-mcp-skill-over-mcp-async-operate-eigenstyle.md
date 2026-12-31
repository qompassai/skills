---
name: ai-mcp-mcp-skill-over-mcp-async-operate-eigenstyle
description: >-
  Operate the eigenstyle MCP server — the user's measured writing
  fingerprint as a tool: check_draft (CLOSE / DRIFTING /
  OFF-VOICE / UNRELIABLE verdicts with source number/URL
  accounting), get_exemplars, get_profile, ingest_sample,
  list_corpus, recompute_fingerprint. Use when scoring a draft
  against the server (not the Python reference), adding corpus
  samples with explicit attribution, or previewing a fingerprint
  recompute. Trigger keywords: eigenstyle, check_draft,
  ingest_sample, recompute_fingerprint, fingerprint bands,
  OFF-VOICE, exemplar bank.
compatibility: Requires the eigenstyle MCP server (project build of record, version 1.0.4) serving the fingerprint tools this skill covers.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: qompass
  content_label: sfw
---


# Eigenstyle — the fingerprint server

Source of record: primo `~/.GH/Qompass/eigenstyle` (main
`24d85841`, workspace/server version **1.0.4**, verified
2026-12-02 — SERVERS.md's 1.0.0 entry is stale). Census:
SERVERS.md §eigenstyle. For *drafting in* the voice, use
`writing-owner-voice-draft` (the measured-voice skill); this skill is
for operating the **server** that measures it.

## Surface (6 tools, rmcp modern-era only)

| Tool | Discipline |
|---|---|
| `check_draft` | Verdict + delta + top contributing features + avoid-list hits. With `source_text`/`source_file_path`, every number and URL from the source is accounted for — dropped numbers/URLs are reported, not smoothed over. |
| `get_exemplars` | Verbatim exemplar paragraphs of one genre — the retrieval bank agents draft against. |
| `get_profile` | Readable profile + fingerprint summary (effective values, user-corrected flags), bands, avoid list. |
| `ingest_sample` | Exactly one of `text`/`file_path`/`url`. Title, genre, authorship (`sole`/`blended`) are **required** — attribution is never silently defaulted. Never recomputes the fingerprint. |
| `list_corpus` | Manifest: metadata, word counts, included flags, totals. Smoke tool of record (expect `sample_count`). |
| `recompute_fingerprint` | Recomputes from included samples and re-derives bands. Always `dry_run: true` first — review induced feature deltas and band shifts before applying. |


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-over-mcp-async-operate-eigenstyle/SKILL.md (~1247 est. tokens)
