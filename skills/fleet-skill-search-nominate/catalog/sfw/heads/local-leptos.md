---
name: dev-rust-leptos-work-on
description: >-
  Work on Leptos 0.8 sites in the project's shape — above all
  qompass.ai: a cargo-leptos SSG prerendered to a static dist/ by an
  axum build-time binary. Covers the islands-first shape decision,
  the checked page-add procedure (page file, mod.rs registration,
  app.rs route, prerender reachability, nav entry, data module),
  CSP-hash discipline for the hydration bootstrap on Leptos
  upgrades, the split WASM profile, WASM-size measurement and
  budgets, and the hydration-complete contract plain-JS subtrees
  (orcid.js) depend on. Use when adding or changing a page on
  qompass.ai, scaffolding from the Rust × Leptos SSG wannier cell,
  upgrading Leptos, or chasing a WASM-size or CSP regression.
  Trigger keywords: leptos, qompass.ai, islands, hydrate,
  prerender, cargo-leptos, CSP hash, wasm bundle.
metadata:
  origin_lane: qompassai
  content_label: sfw
---


# Leptos — the project SSG contract (qompass.ai + the wannier cell)

One job: Leptos work in this project follows one shape — a mostly
static site, prerendered to files, hydrating only its interactivity
— and the procedures that keep that shape true are written down
here, so a page-add, a Leptos upgrade, or a size regression is a
checked drill instead of rediscovered knowledge.

Authored 2026-12-09 as the companion to the Rust × Leptos SSG
wannier cell (branch `pax/wannier-fw-leptos-20261209` in the primo
wannier mirror). Sources of record: the Leptos review
(`~/workspace/leptos-review-20261209/REVIEW.md` — measured baseline,
findings F1–F6, candidates C1/C2) and the live site tree
(`~/workspace/qompass-ai-site-src/`). Where the cell's pattern and
this skill ever disagree, the review plus live site evidence
govern, and the disagreement is named, not silently resolved.

## References index

Load this body first; open references on demand.

- `references/islands.md` — the Islands pattern in depth: the
  book's mechanics (`islands` feature, `hydrate_islands`,
  `#[island]`), its measured example, and what islands mode
  changes about navigation and bundle growth.
- `references/binary-size.md` — the book's WASM binary-size
  checklist (profile split, compressed serving, nightly
  build-std, code splitting) with the project's measured numbers
  and the measurement protocol.
- `references/hydration-bugs.md` — the hydration-bug catalogue:
  the book's cases, the project's marker-node case behind the
  hydration-complete contract, and the checks that were run and
  came back clean.
- `references/docs-digest.md` — the version-pinned (0.8.23)
  digest of the official Leptos docs added by the Rust framework
  templates programme (W2 Leptos lane, 2026-12-12): core
  types/traits and entry points, the idiomatic bootstrap, the
  component/render model, the error model, the documented
  headless SSR test route (`RenderHtml::to_html`), the full
  feature graph, and the core/surface split notes — every claim
  cited to its official page (URL + section).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-leptos-work-on/SKILL.md (~4686 est. tokens)
- references/binary-size.md — 3693 bytes
- references/docs-digest.md — 12219 bytes
- references/hydration-bugs.md — 3001 bytes
- references/islands.md — 2940 bytes
- skill.yaml — 778 bytes
