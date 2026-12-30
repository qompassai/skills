---
name: dev-proto-tiger-style-apply-tiger-style
description: >
  Write or review Protocol Buffers schemas in the user's Tiger Style: safety-first
  standard treating .proto files as wire contracts with explicit presence
  semantics, reserved-number discipline, and bounded message shapes. Use when
  writing, regenerating, reviewing, or debugging .proto schemas, buf
  workspaces, or generated-code boundaries. Toolchain pairing: proto for LSP
  (per Diver's LANG_TODO tracker; server support for proto is young, so the
  compiler is the gate), buf format for formatting (clang-format also
  catalogued in Diver), buf lint and protolint for linting; no DAP - a schema
  language has no debugger. Covers proto3 house dialect with editions
  awareness, field-number allocation and reservation, implicit vs explicit
  presence, packed repeated fields, map and oneof discipline, breaking-change
  gates with buf breaking, and half-adversarial test splits. Trigger keywords:
  proto3, editions, field number, reserved, oneof, buf lint, buf breaking,
  protoc, wire compatibility.
license: Apache-2.0
compatibility: >
  Requires protoc (36.1 on primo at census) for the compile gate and buf 1.73+ for formatting, lint, and breaking-change checks. Built for Neovim with the user's diver config (LSP per LANG_TODO; formatters/buf_format, formatters/clang_format; linters/buf_lint, linters/protolint); usable by any coding agent that can read the guide and invoke the toolchain.
metadata:
    language: proto
    lsp: proto
    formatter: buf
    dap: not-applicable
    scip_indexer: not-configured
    content_label: sfw
allowed-tools: Read Edit Bash
---


# Tiger Style Proto

## Purpose

Apply the user's Tiger Style standard to Protocol Buffers schemas.
Priority order, always: **Safety > Performance > Developer Experience.**
The full guide lives in
[references/TIGER_STYLE_PROTO.md](references/TIGER_STYLE_PROTO.md); this
file is the operational core. When the two disagree, the full guide wins.
A `.proto` file is a wire contract that other people's binaries depend
on: the schema is the assertion system, and `protoc` plus `buf breaking`
are the gates that keep a careless edit from becoming a silent data loss.

**Project consumer of record:** rose's protocol shape is decided —
gRPC-primary, package `rose.core.v1`, with WebTransport as a second,
explicitly experimental adapter (ALIGNMENT_SYNTHESIS / MEMORY.md).
Project proto work names that package shape; do not invent a competing
package or transport for rose.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-proto-tiger-style-apply-tiger-style/SKILL.md (~1821 est. tokens)
- references/OPERATIONS.md — 9019 bytes
- references/TESTING_AND_REFERENCE.md — 6626 bytes
- references/TIGER_STYLE_PROTO.md — 20051 bytes
- skill.yaml — 1259 bytes
