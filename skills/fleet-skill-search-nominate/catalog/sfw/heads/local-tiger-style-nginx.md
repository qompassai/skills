---
name: dev-nginx-tiger-style-apply-tiger-style
description: >
  Write or review nginx configuration in the user's Tiger Style: safety-first standard treating nginx.conf as a declarative program with explicit matching order, bounded workers and buffers, and deny-by-default exposure. Use when writing, regenerating, reviewing, or debugging nginx configuration - especially reverse proxies, static serving, and TLS termination. Toolchain pairing: nginx for LSP (per Diver's LANG_TODO tracker), nginxfmt for formatting (Diver catalogues nginxfmt for the nginx filetype), no linter is catalogued for nginx in Diver and the server's own nginx -t is the gate; no DAP - a configuration language has no debugger. Covers context and inheritance discipline (including the array-directive trap), location matching order, the if-is-evil rule, upstream and rate-limit bounds with units, TLS floors, and half-adversarial test splits. Trigger keywords: nginx.conf, location, proxy_pass, upstream, limit_req, try_files, server_tokens, reload. See references/TIGER_STYLE_NGINX.md for the full guide.
license: Apache-2.0
compatibility: >
  Requires nginx (1.30.5 on primo at census) for the nginx -t gate; nginxfmt is catalogued in Diver and its own availability is probed per machine (§2 of the guide records the primo result). Built for Neovim with the user's diver config (formatters/nginxfmt; LSP per LANG_TODO); usable by any coding agent that can read the guide and invoke the toolchain.
metadata:
    language: nginx
    lsp: nginx
    formatter: nginxfmt
    dap: not-applicable
    scip_indexer: not-configured
    content_label: sfw
allowed-tools: Read Edit Bash
---


# Tiger Style Nginx

## Purpose

Apply the user's Tiger Style standard to nginx configuration. Priority
order, always: **Safety > Performance > Developer Experience.** The full
guide lives in
[references/TIGER_STYLE_NGINX.md](references/TIGER_STYLE_NGINX.md);
this file is the operational core. When the two disagree, the full
guide wins. An nginx config is a program that decides what the public
internet can reach: its failure modes are exposure, silent inheritance
surprises, and unbounded resource commitments — so the config states
its contracts the way code does.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-nginx-tiger-style-apply-tiger-style/SKILL.md (~1803 est. tokens)
- references/ARCH_TESTING_AND_SOURCES.md — 5728 bytes
- references/OPERATIONS_DETAIL.md — 5397 bytes
- references/REFERENCE_MODULE.md — 5488 bytes
- references/TIGER_STYLE_NGINX.md — 19599 bytes
- references/WORKED_EXAMPLES.md — 3756 bytes
- skill.yaml — 1239 bytes
