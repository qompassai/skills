---
name: ai-mcp-mcp-skill-over-mcp-async-operate-qxet
description: "Qxet — the fleet's content-addressed store for large binary artifacts (model weights, datasets, checkpoints): FastCDC chunking, SHA-256-addressed deduplicated chunks, canonical-JSON manifests, hash-verified fail-closed reads. Faces: the qxet CLI (qxet-cli) and qxet-serve (MCP modern era 2026-07-28 + A2A on 127.0.0.1:8735 + CLI verbs over one shared dispatch). Use when storing, fetching, listing, verifying, or garbage-collecting large artifacts with content IDs, or wiring qxet into a pipeline."
compatibility: Requires the qxet CLI (qxet-cli) or qxet-serve (MCP modern era only, or A2A on loopback) and a store directory holding config.toml or discoverable from the working directory.
metadata:
  content_label: sfw
---


# Qxet

Qxet (Quality AI eXchange) is the project's local content-addressed
store for large binary artifacts — model weights, datasets,
checkpoints. Its guarantees are the point:

- **Content-defined chunking** (FastCDC, 16 KiB min / 64 KiB avg /
  256 KiB max): identical content chunks identically, so dedup
  works across artifacts and near-duplicates share chunks.
- **SHA-256 addressing everywhere**: chunk files are named by
  their hash; a manifest's ID is the SHA-256 of its canonical
  JSON form. The content ID `qxet:<sha256>` is the handle.
- **Fail-closed reads**: every get rehashes every chunk; a
  mismatch or a missing chunk is a typed refusal and leaves
  nothing behind. Output is temp-file + rename, only after the
  whole artifact verifies.
- **Stores are user data**: a store lives where the user put it
  (`.qxet/` in a chosen directory). Store resolution mirrors the
  CLI exactly: explicit path (opened if it holds `config.toml`,
  else a discovery start) → serve default (`--store` /
  `QXET_STORE` / config) → discovery from the working directory.

## Faces

- **`qxet` (qxet-cli)** — the v0.1 CLI: `init`, `put`, `get`,
  `list`, `verify`, `gc` (gc is dry-run unless `--apply`).
- **`qxet-serve`** — the protocol faces over the same core, one
  shared dispatch:
  - MCP over stdio (`qxet-serve mcp`), modern era 2026-07-28
    only, behind the fleet era guard (legacy `initialize` →
    `-32022`). Tools: `store_init`, `store_put`, `store_get`,
    `store_list`, `store_verify`, `store_gc` (dry-run default),
    `selftest`.
  - A2A over HTTP (`qxet-serve a2a`, default `127.0.0.1:8735`):
    card at `/.well-known/agent-card.json`; `message/send` tasks
    whose data part is `{"tool": ..., "arguments": {...}}`.
  - Combined face (`qxet-serve serve`): the MCP stdio face and
    the A2A HTTP face served together in one process (the
    binary's own header: "`serve` (both)"; verified in source
    2026-12-19, `crates/qxet-serve/src/main.rs`).
  - CLI verbs (`init/put/get/list/verify/gc`, `tools-list`,
    `card`, `server-json`, `server-card`) over the same dispatch.

Typed failures are `QX-*` codes (`QX-ARG`, `QX-CONFIG`,
`QX-CORRUPT-CHUNK`, `QX-CORRUPT-MANIFEST`, `QX-INVALID-ID`,
`QX-INVALID-NAME`, `QX-IO`, `QX-MISSING-CHUNK`,
`QX-NO-SUCH-ARTIFACT`, `QX-STORE-NOT-FOUND`, `QX-TOO-LARGE`,
`QX-TOOL`, `QX-TIMEOUT`) — values callers can branch on, never
bare prose.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-over-mcp-async-operate-qxet/SKILL.md (~2293 est. tokens)
