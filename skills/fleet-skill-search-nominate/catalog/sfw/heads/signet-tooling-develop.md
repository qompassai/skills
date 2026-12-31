---
name: signet-tooling-develop
description: >-
  Work on signet, the project's clean-room post-quantum crypto tooling:
  hybrid X25519 + ML-KEM-768 file envelopes (signetfile/1), an offline
  passphrase-wrapped CA minting short-lived principal certs
  (signetcert/1), holder-signed attestations (signetatt/1), the pure
  decide() lane-wall policy, threshold key groups over a vendored
  sharks crate, and the signetd key-custody daemon. Use when editing
  signet code or records, working on the landed bloch principal
  integration, auditing a primitive or KAT, or checking tranche scope
  and gates. Trigger keywords: signet, signetd, signetfile,
  signetcert, signetatt, ML-KEM, suite W1, bloch-promoter cert,
  sharks threshold.
metadata:
  origin_lane: qompassai
  content_label: sfw
---


# Signet — clean-room PQ crypto tooling

Record of record: `~/workspace/signet-20261202/RECORD.md` (read it
before any signet work; it carries the tranche history, gate tables
and rule-13 deviations). Spec of record:
`~/workspace/pq-tooling-determination-20261202/DETERMINATION.md`.
Signet is **not** an MCP server — it is a crate family plus a
daemon (0 MCP tools); its project role is closing the bloch
principal gap (the MCP stdio context carries no authenticated
principal). Live state below was re-derived from primo artefacts
on 2026-12-19 (GQ-05 refresh); the artefact trail is in
`references/live-census-20261219.md`.

## Install state (live, primo)

- Installed at primo `/opt/signet/` (`bin/`, `config/`, `specs/`,
  `tools/`); the daemon is `/opt/signet/bin/signetd` (build of
  2026-12-15, sha256 `7cfe00596107a407cc2d7cc3bfca88e3dd114bbaeeba243571eb2423854cfdc0`;
  the pre-XDG binary is kept beside it as
  `signetd.bak-20261215-xdg`).
- Version **0.1.0** — primo `/opt/signet/specs/server.json`,
  `/opt/signet/specs/agent-card.json`, and the mirror's
  `crates/signetd/Cargo.toml` all read 0.1.0. signetd has no
  `--version` flag in its source (no CLI parsing at all); do not
  probe it with unknown arguments — an unconfigured invocation
  tries to start the daemon.
- The specs pair is a discovery record authored 2026-12-11 from
  sourceCommit `2629b4c`, **not** install-generated — and it is
  stale on config: it still says "environment-only
  configuration", which the 2026-12-15 XDG landing superseded
  (below). Trust the binary and the mirror code over the card on
  config shape.
- Mirror: primo `~/.GH/Qompass/signet`. Local `main` sits at
  `10e54a6`, **behind origin/main by 2** (`6ce19f6` XDG config,
  `aeaf9dd` changeset ledger) at census time — read config truth
  from `origin/main`, not the local checkout.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/signet-tooling-develop/SKILL.md (~1992 est. tokens)
