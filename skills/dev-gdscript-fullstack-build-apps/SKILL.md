---
name: dev-gdscript-fullstack-build-apps
description: >-
  Build a complete Godot 4 game or app in GDScript, full stack:
  project shape (project.godot, scene tree, autoloads), GDScript
  scripts under Tiger Style, data and resources (Resource classes,
  .tres data, config), save systems with versioned formats, and GUT
  tests wired in from day one. Composes the Godot Tiger Style pair
  and the project Godot scene-builder: draft the node tree from a
  spec, create containers before contents, set required properties
  explicitly, verify with a headless run. Use when starting,
  extending, or restructuring a Godot project in GDScript. Trigger
  keywords: Godot project, full-stack Godot, scene tree, autoload,
  save system, Resource, project.godot, GUT, headless build.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# GDScript full-stack — building whole Godot apps

One job: a Godot project that is complete as an application, not a
pile of scenes — structure, scripts, data, saves, and tests all
present from the first working build, each layer built in its own
idiom and verified headlessly.

This skill is an adaptation (ADAPT cell): it composes existing
project material into the full-stack shape. The language and engine
standard is `dev-gdscript-tiger-style-apply-tiger-style` plus
`dev-gdscript-godot-apply-tiger-style` — apply both to every file
this skill produces. Scene construction follows
`ai-mcp-mcp-skill-over-mcp-async-build-godot-scenes`: spec first,
containers before contents, required properties explicit, run to
verify. Testing depth lives in `dev-gdscript-testing-write-tests`;
test-first work in `dev-gdscript-tdd-drive-development`.

## Project shape — the layers

- **Entry / project layer:** `project.godot` (main scene, autoloads,
  input map, display and physics settings named, not defaulted
  silently), `export_presets.cfg` when exports are in scope.
  Autoloads are few and named for the service they carry (save,
  config, audio, state) — an autoload is a global contract, not a
  junk drawer.
- **Scene layer:** one scene per screen, level, or entity family;
  the tree is drafted on paper from the spec before it is built.
  Composition over inheritance: shared behaviour arrives as child
  scenes and components, not deep script class chains.
- **Script layer:** GDScript under Tiger Style — static typing,
  official file layout, named constants for every bound, explicit
  validation of external input as ordinary control flow (never
  `assert()`, which release builds strip).
- **Data / resource layer:** game data as `Resource` subclasses
  with exported, typed fields, saved as `.tres` where a human edits
  them; bulk or generated data as JSON or CSV read through one
  loader that validates shape and range before any consumer sees a
  value. No data literal scattered through gameplay scripts.
- **Save layer:** one save module owns all persistence. Saves are
  versioned dictionaries written through `ConfigFile` or a
  checksummed binary/JSON file under `user://`; loading validates
  version, shape, and ranges, and a corrupt or future-version save
  is rejected visibly, never half-applied.
- **Test layer:** GUT tests exist from the first feature, not the
  last week — `test/` mirroring the script tree, unit tests for
  logic and scene tests for composed behaviour, run headlessly in
  the gate below.

## Procedure

1. **Spec first.** Name the app's screens/systems, the scene tree
   per scene, the data resources and their fields, and the save
   format (fields, version, migration rule) before building. The
   spec is the document of record; drift is amended explicitly.
2. **Scaffold and import.** Create the project, set the main scene
   and autoloads, then prove the empty project imports and runs
   headlessly (Gate) before any feature lands.
3. **Build scenes from the draft tree.** Container before contents,
   children in tree order, every required property set explicitly —
   a collision shape left null is an unfinished node. Asset
   references are `res://` paths only.
4. **Attach scripts last**, one behaviour per script, signals for
   cross-node communication, groups sparingly and named. Bounded
   `_process`/`_physics_process` work: named per-frame budgets,
   no unbounded loops over scene contents.
5. **Wire data through the loader** and the save module through
   its single owner. Gameplay code asks the save module; it never
   touches `user://` itself.
6. **Tests with each feature** (see the testing skill for idiom):
   the feature's validation tests and its adversarial counterpart
   land in the same change.
7. **Gate, then export.** The headless gate passes on a scratch
   copy before any export preset runs; exports are verified by
   launching the exported build headlessly where the preset
   allows, not by the export's exit code alone.

## Headless discipline

Godot passes can lie: a runtime error can hang instead of failing,
and a zero exit code does not prove the work happened. Every
headless run is bounded by `timeout`, driven by argv (never a
shell string), and judged on three signals together — exit code,
the job's own `OK <job>` sentinel on stdout, and stderr free of
`SCRIPT ERROR`/`ERROR:` lines. Any Godot pass writes into the
project (`.godot/`, `.gd.uid` sidecars), so gates run on a scratch
copy, never on the only copy of a project.

## Dynamic tool loading

Default surface: this skill plus the two Tiger Style skills.
Load the scene-builder when a scene is being constructed or
reviewed; load `dev-gdscript-testing-write-tests` when writing
the test layer; load `dev-gdscript-tdd-drive-development` when a
feature is being driven test-first. Nothing else loads by default.

## Gate

- Import: `timeout 120 godot --headless --path <scratch-project> --import`
  — exit 0, no `SCRIPT ERROR` lines.
- Run: `timeout 60 godot --headless --path <scratch-project> --quit-after 120`
  on the main scene — clean log, sentinel from the project's own
  smoke check where one exists.
- Tests: `timeout 300 godot --headless --path <scratch-project> -s addons/gut/gut_cmdln.gd -gdir=res://test -gexit`
  — GUT reports zero failing tests; the count is recorded, not
  paraphrased.
- Style: every GDScript file passes review under the Tiger Style
  pair; `gdformat --check` / `gdlint` run where the toolkit is
  installed, and their absence is reported, not skipped silently.

## Pitfalls

- **Scene-first, data-never** — values hard-coded in scripts make
  balancing, localisation, and tests rewrite code. Catch: the
  data layer exists before the second feature.
- **Save format by accident** — the first `store_var` becomes the
  forever format. Catch: version field and validation on day one;
  migrations are named functions, tested with old-format fixtures.
- **Autoload sprawl** — every system a singleton, every singleton
  reaching into the others. Catch: autoloads carry services with
  narrow interfaces; scene-local state stays in scenes.
- **Trusting the exit code** — see Headless discipline. A build
  nobody ran headlessly is an unverified claim.
- **Editor-only verification** — clicking through the editor is
  not a gate and leaves no record. All verification is headless,
  bounded, and logged.
