---
name: ai-mcp-mcp-skill-over-mcp-async-operate-bloch
description: >-
  Operate bloch, the project's fleet memory CLI+MCP: codebase maps
  plus cross-repo memory (propose / promote / reclassify) under
  Bloch lane law — birth metadata from birth, content labels from
  the closed set, the lane wall at memory_promote, hash-bound
  proposals, and signet principal attestation. Use when filing,
  promoting, or reclassifying a lesson/memory, when a candidate
  is refused by name, or when checking what may cross lanes.
  Mechanism only in this skill. Trigger keywords: bloch,
  memory_propose, memory_promote, lane wall, birth metadata,
  content_label, origin_lane, reclassification, owner tap,
  signet attestation, content_sha256.
compatibility: Requires the bloch CLI/MCP (project build of record) and a lane identity with its birth metadata; promotion acts additionally require the signet principal attestation route.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: qompass
  content_label: sfw
---


# Bloch — fleet memory under lane law

Sources of record: primo `~/.GH/Qompass/bloch`; census
`~/workspace/mcp-conformance-20261019/SERVERS.md` §bloch;
hardening + signet records
`~/workspace/bloch-promote-hardening-20261202/RECORD.md` and
`~/workspace/bloch-signet-integration-20261202/RECORD.md`.
This skill states **mechanism** only — never worked
examples or lesson content from any lane.

## HOLD — read before touching the repo (2026-12-02)

Bloch main is at `ce0e1cd2` (promote hardening, suite 147/0).
The signet integration (commits `d856a70` + `62882f2`, suite
164/0) sits **local-only** on branch
`pax/bloch-signet-integration-20261202` (checked-out tree reads
version 0.5.0) and is **not pushed**: it path-depends on the
sibling signet checkout, so the GitHub tree would not build
standalone. Do not fork, bump, or build out bloch until that
landing resolves. Census and skill work proceed; code does not.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-over-mcp-async-operate-bloch/SKILL.md (~2560 est. tokens)
