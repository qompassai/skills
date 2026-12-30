---
name: dev-rust-python-port-code
description: >-
  Port a Python app to Tiger Style Rust, project shape: fathom census
  first (census_python_app / census_combined_app — .pyc inventory,
  module graph, distribution metadata, entry points,
  Flask/FastAPI/Django route literals); framework semantics from
  Python frameworks tracker; per-module port into wannier cell
  (framework-free core + pinned surface crate, edition 2024,
  workspace.package inheritance) via phlow planner/coder/reviewer
  loop; oracle differential vs original. Python idiom mapping;
  framework mapping (Flask, FastAPI, Django, Celery, Click/Typer,
  Pydantic, SQLAlchemy, pytest); Tiger Style contract checklist;
  failure modes: silent semantic drift, transliteration without
  behaviour, dependency substitution without crates.io availability
  check. Use: porting/rewriting/reviewing such a port (app, service,
  CLI, library) to Rust. Trigger keywords: python to rust, port
  python, flask rust, fastapi rust, django rust, census_python_app,
  oracle differential, wannier cell port.
metadata:
  origin_lane: porting-skills-20261215
  content_label: sfw
license: Apache-2.0
---


# Python → Rust porting — census first, behaviour first

One job: move a Python application into Rust without losing what
the Python application *does*. The port is not a translation of
its text; it is a re-implementation of its measured behaviour in
the project shape — a framework-free core crate holding the domain
logic and its typed errors, and one surface crate that alone
touches the framework, the runtime, and the outside world — proven
against the original by an oracle differential, module by module.

Source: project-original. This skill is project-authored method,
not an adaptation of any external text; no external code or prose
is copied. Adaptation basis: project-original. Inputs of record:
the fathom Python/JS RE census record
(`~/workspace/fathom-pyjs-re-20261215/RECORD.md` — its capability
findings scope the census stage below and the limits the port
must respect), the Python frameworks tracker
(`~/workspace/python-frameworks-wannier-20261215/TRACKER.md` —
source-framework semantics), and the project target shapes carried
by the sibling framework skills `dev-rust-axum-work-on`, `dev-rust-actix-work-on`, and
`dev-rust-clap-work-on`. Lane record of record:
`~/workspace/porting-skills-20261215/RECORD.md`.

Attribution: project-original work by the porting-skills lane;
fathom, phlow, and wannier are project tools named as the
pipeline's instruments, not external sources.

## References index

Load this body first; open references on demand.

- `references/mapping-tables.md` — the full Python→Rust idiom
  mapping tables: values and collections, control flow and
  errors, object model, concurrency, standard-library hot spots,
  and the per-framework mapping (Flask / FastAPI / Django /
  Celery / Click·Typer / Pydantic / SQLAlchemy / pytest).
- `references/framework-semantics.md` — what each major source
  framework actually guarantees (routing, validation, ORM,
  task, and CLI semantics from the Python frameworks tracker),
  stated as the behaviour the Rust port must reproduce — and the
  behaviours Python frameworks provide implicitly that Rust
  provides not at all unless the port adds them.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/dev-rust-python-port-code/SKILL.md (~4153 est. tokens)
- references/framework-semantics.md — 5162 bytes
- references/mapping-tables.md — 9190 bytes
- skill.yaml — 1050 bytes
