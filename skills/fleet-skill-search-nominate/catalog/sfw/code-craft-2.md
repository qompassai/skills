# Code craft & language style — SFW scope skill catalog

Derived artefact of the fleet skill census — regenerate, never hand-edit.
Category intent: writing/reviewing code in a named language or stack: tiger-style, API design, clippy, LSP, Salesforce/Firebase

## dev-nginx-tiger-style-apply-tiger-style
Write or review nginx configuration in the user's Tiger Style: safety-first standard treating nginx.conf as a declarative program with…
— keys: configuration, nginx.conf, nginxfmt, location, tls, diver, matching · also in: fleet-members

## dev-nix-tiger-style-apply-tiger-style
Write or review Nix expressions in the user's Tiger Style: safety-first Nix standard with explicit contracts, assertions, bounded work,…
— keys: expressions, 166, flake.nix, nix-debug-adapter, nix.md, nixd, nixfmt

## dev-proto-tiger-style-apply-tiger-style
Write or review Protocol Buffers schemas in the user's Tiger Style: safety-first standard treating .proto files as wire contracts with…
— keys: buf, .proto, editions, oneof, presence, proto3, wire

## dev-python-tiger-style-apply-tiger-style
Write or review Python code in the user's Tiger Style: safety-first Python standard with explicit contracts, assertions, bounded work, and…
— keys: exception, asyncio, chaining, debugpy, python.md, ruff-format, signatures

## dev-r-tiger-style-apply-tiger-style
Write or review R code in the user's Tiger Style: safety-first R standard with explicit contracts, bounded vectorised work, and…
— keys: air, recycling, lazy, vapply, diver, attach-only, data.frame

## dev-rego-tiger-style-apply-tiger-style
Write or review Rego policies in the user's Tiger Style: safety-first standard treating policies as pure, total decision functions with…
— keys: opa, regal, partial, policies, undefined, admission, diver

## dev-ruby-tiger-style-apply-tiger-style
Write or review Ruby code in the user's Tiger Style: safety-first Ruby standard with explicit contracts, assertions, bounded work, and…
— keys: rubocop, rescue, string, exception, matching, pattern, frozen

## dev-rust-clippy-burn-down
Drive a Rust workspace to strict clippy green (`-D warnings`, all targets, all features) incrementally and reviewably — one full-workspace…
— keys: workspace, lint, has, begin, curative, debt, force-warn

## dev-rust-slint-work-on
Work on Slint 1.19.1 user interfaces in the project shape: Slint is the project's one game face, and every Slint surface follows the…
— keys: .slint, slint-build, surface, core, shell, 1.19.1, build.rs · also in: character-animation, game-building

## dev-scala-tiger-style-apply-tiger-style
Write or review Scala code in the user's Tiger Style: safety-first Scala standard with explicit contracts, assertions, bounded work, and…
— keys: total, effect, exhaustivity, functional-core, futures, given, imperative-shell

## dev-slang-tiger-style-apply-tiger-style
Write or review Slang shader code (the shader-slang language, .slang) in the user's Tiger Style: safety-first standard with explicit…
— keys: slangc, shader, capability, idifferentiable, require, slangd, switch

## dev-slint-tiger-style-apply-tiger-style
Write or review Slint in the user's Tiger Style: safety-first standard for the project's one game face (Slint 1.19.1) with explicit…
— keys: editor, motion, .slint, component, state, owns, app-wide · also in: game-building

## dev-soql-tiger-style-apply-tiger-style
Write or review SOQL queries in the user's Tiger Style: safety-first Salesforce Object Query Language standard with declared result…
— keys: query, apex, queries, relationship, dynamic, injection, mode

## dev-sql-tiger-style-apply-tiger-style
Write or review SQL in the user's Tiger Style: safety-first SQL standard with explicit result contracts, constraints as the schema-level…
— keys: migration, transaction, injection, queries, null, linting, connection-free

## dev-starlark-tiger-style-apply-tiger-style
Write or review Starlark (.bzl, BUILD, WORKSPACE, MODULE.bazel) in the user's Tiger Style: safety-first standard for a deterministic,…
— keys: bazel, buildifier, evaluation, language, .bzl, depset, module.bazel

## dev-swift-tiger-style-apply-tiger-style
Write or review Swift code in the user's Tiger Style: safety-first standard with explicit contracts, bounded work, and disciplined…
— keys: sendable, sourcekit-lsp, swift-format, swiftly, swiftpm, throws, ownership

## dev-toml-tiger-style-apply-tiger-style
Write or review TOML documents and the loaders that consume them in the user's Tiger Style: safety-first standard treating TOML as a…
— keys: taplo, datetime, configuration, format, has, discipline, 64-bit

## dev-triton-tiger-style-apply-tiger-style
Write or review Triton kernels in the user's Tiger Style: safety-first Triton standard with explicit kernel contracts, bounded autotuning,…
— keys: kernels, constexpr, tl.dot, triton.jit, kernel, rtx, serving

## dev-typescript-tiger-style-apply-tiger-style
Write or review TypeScript code in the user's Tiger Style: safety-first TypeScript standard with explicit contracts, assertions, bounded…
— keys: deno, node, strict, native, target, api, -era

## dev-typst-tiger-style-apply-tiger-style
Write or review Typst documents and templates in the user's Tiger Style: safety-first typesetting standard with explicit contracts,…
— keys: preview, tinymist, typesetting, compile, show, rule, templates · also in: research-writing

## dev-vim-tiger-style-apply-tiger-style
Write or review Vim script in the user's Tiger Style: safety-first standard for Vim 9 and legacy dialects with explicit contracts, bounded…
— keys: autoload, script, abort, vim9, vint, function, catalogued

## dev-vimdoc-tiger-style-apply-tiger-style
Write or review Vim help files (vimdoc) in the user's Tiger Style: safety-first standard for plugin documentation with a verified tag…
— keys: help, tag, vim, .txt, helptags, modeline, width

## dev-visualforce-tiger-style-apply-tiger-style
Write or review Visualforce in the user's Tiger Style: safety-first Visualforce standard with explicit page contracts, a budgeted view…
— keys: apex, pages, soql, salesforce, output, rules, budgeted

## dev-yaml-tiger-style-apply-tiger-style
Write or review YAML documents in the user's Tiger Style: safety-first YAML standard with explicit schemas, disciplined quoting, bounded…
— keys: yamlfmt, yamllint, anchors, keys, safe, schema, actions · also in: character-animation

## dev-zig-tiger-style-apply-tiger-style
Write or review Zig code in the user's Tiger Style: safety-first Zig standard with explicit contracts, error-union handling, bounded work,…
— keys: allocators, code, error, allocator, comptime, comptime-heavy, error-union

## diver-docs-query
Query versioned language-reference metadata instead of curling docs. Use before fetching any language documentation, stdlib reference, or…
— keys: curling, language-reference, version-accurate, fetching, stdlib, syntax, costs

## diver-lsp-regenerate-configs
Regenerate Neovim LSP configs in qompassai/diver with code-action support. Use when adding code actions to a diver lsp/<server>_ls.lua…
— keys: code-action, ls.lua, qompassai, neovim, actions, asks, config

## firebase-ai-logic-integrate
Integrates Firebase AI Logic (formerly Vertex AI for Firebase) into mobile and web apps (Android, iOS, Web, and Flutter) to call Gemini…
— keys: gemini, models, web, app, formerly, initializing, integrates

## firebase-cli-setup
Provides foundational Firebase CLI setup, CLI installation, version checks (`firebase-tools@latest --version`), CLI login (including…
— keys: login, project, creation, hosting, app, config, --no-localhost

## firebase-firestore-manage
Sets up, manages, queries, and configures Cloud Firestore databases (Standard/Enterprise edition), including data modeling, security rules,…
— keys: databases, indexes, sdk, subagent, queries, data, security · also in: research-writing

## fleet-skills-generate-formal-verification
Generate a project-local skill that formally verifies the code where a bug costs the most and tests reach the least, in any language, with…
— keys: formally, reach, code, tests, bug, model-check, project-local · also in: fleet-members

## fleet-tiger-style-maintain
Maintain the fleet's 73 dev-*_tiger-style_* guides with a recurring audit loop: a driver gathers each guide, live upstream/toolchain…
— keys: model, driver, rose, step, tiger-style, guide, evidence · also in: fleet-members
