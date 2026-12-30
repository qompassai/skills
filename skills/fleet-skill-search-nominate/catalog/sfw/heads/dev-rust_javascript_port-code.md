---
name: dev-rust-javascript-port-code
description: >-
  Port JavaScript/TypeScript to Tiger Style Rust, project shape: fathom
  census first (analyze_javascript_application/source trees;
  census_js_bundle/build output; census_combined_app/JS frontend +
  Python backend); framework semantics from frameworks tracker (incl.
  Python-combination classes a-e); per-module wannier port
  (framework-free core + pinned surface crate) via phlow
  planner/coder/reviewer loop; oracle differential vs original. Idiom
  mapping; framework mapping
  (React/Vue/Angular/Svelte/SvelteKit/Next.js/Nuxt, Express-class,
  htmx/Alpine templates, PyScript/Brython/Transcrypt
  Python-in-browser); contract checklist; failure modes: silent
  semantic drift, transliteration without behaviour, dependency
  substitution without crates.io availability check. Use:
  porting/rewriting/reviewing such ports
  (app/frontend/server/Electron) to Rust. Trigger keywords: javascript
  to rust, typescript to rust, port js, port ts, react rust, node
  rust, census_js_bundle, oracle differential, wannier cell port.
metadata:
  origin_lane: porting-skills-20261215
  content_label: sfw
license: Apache-2.0
---


# JavaScript/TypeScript → Rust porting — census first, behaviour first

One job: move a JavaScript or TypeScript application into Rust
without losing what the application *does* — including the parts
that exist only in its build output, its bundler configuration,
and its runtime's implicit coercions. The port is a
re-implementation of measured behaviour in the project shape —
a framework-free core crate holding the domain logic and its
typed errors, and one surface crate that alone touches the UI
framework, the HTTP framework, the runtime, and the outside
world — proven against the original by an oracle differential,
module by module.

Source: project-original. This skill is project-authored method,
not an adaptation of any external text; no external code or
prose is copied. Adaptation basis: project-original. Inputs of
record: the fathom Python/JS RE census record
(`~/workspace/fathom-pyjs-re-20261215/RECORD.md` — its capability
findings scope the census stage below, in particular the split
between source-tree census and build-output census), the JS
frameworks tracker
(`~/workspace/js-frameworks-wannier-20261215/TRACKER.md` —
source-framework semantics and the Python-combination
classification), and the project target shapes carried by the
sibling skills `dev-rust-axum-work-on`, `dev-rust-dioxus-work-on`, `dev-rust-leptos-work-on`,
`dev-rust-yew-work-on`, `dev-rust-gpui-work-on`, and `dev-rust-egui-work-on`. Lane record of
record: `~/workspace/porting-skills-20261215/RECORD.md`.

Attribution: project-original work by the porting-skills lane;
fathom, phlow, and wannier are project tools named as the
pipeline's instruments, not external sources.

## References index

Load this body first; open references on demand.

- `references/mapping-tables.md` — the full JS/TS→Rust idiom
  mapping tables: values and the coercion minefield, objects
  and the type system (TS interfaces, unions, `any`/`unknown`),
  control flow and errors, async and the event loop, the DOM
  and component model, and the per-framework mapping.
- `references/framework-semantics.md` — what each major source
  framework actually guarantees (rendering model, state,
  routing, server semantics — from the JS frameworks tracker),
  the tracker's Python-combination classes (a)–(e) and what
  each class means for a combined-app port, and the behaviours
  JS runtimes provide implicitly that Rust provides not at all
  unless the port adds them.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-javascript-port-code/SKILL.md (~4545 est. tokens)
- references/framework-semantics.md — 6893 bytes
- references/mapping-tables.md — 9878 bytes
- skill.yaml — 1238 bytes
