---
name: game-engine-compose-godot-entities
description: >-
  Entity composition discipline for ~/app authoring: an
  entity is an orchestrator root plus single-responsibility components
  (health, velocity, hitbox, status, input, visual sync); components
  report up by events and receive work by calls down; dependencies are
  injected explicitly, never discovered by tree position; state lives
  as child state where that is the model. Use when designing an
  entity, splitting a god-object script, or reviewing component wiring
  in a scene spec. Trigger keywords: composition, orchestrator,
  has-a, component, health component, velocity component, signal up
  method down, dependency injection.
license: Apache-2.0
metadata:
  domain: game-development
---

# Composition — orchestrator root, selfish components

## Source

Adapted in the project's own words from the `godot-composition` skill
in the the workstation Godot skills pack (`~/.godot/skills` on
the workstation, a the workstation path), reviewed in the authoring machine
`records/` (CENSUS.md, verdict
ADAPT-AS-SKILL, rank (c)4; its app-flavoured sibling
`godot-composition-apps` was SKIP as a near-duplicate — one skill, not
two, and this is it). Licence: none found anywhere in the source pack;
treated as most permissive under the project NO-LICENCE standard; the terms ledger records "licence: none
found". No source prose or code copied.

## Purpose

Inheritance stacks ("entity → living → character → player") are how
game code turns brittle. The project form is has-a: an entity owns
components, each component does one job and knows nothing about who
owns it, and a thin root wires them together. This matches the project
editor command-stack standard: the root's wiring is inspectable data,
not logic buried in a class hierarchy.

## The shape

- **Orchestrator root.** Owns the component set, holds the entity's
  cross-component state decisions, and routes: reads component events,
  calls component methods. The root contains no domain logic of its
  own — if a rule about health lives in the root, it belongs in the
  health component.
- **Component.** One responsibility, a typed public surface, its own
  state. Canonical examples: health (values, damage, death event),
  velocity (acceleration/friction toward a target), hitbox/hurtbox
  (damage routing), status effects (timed modifier stack), input
  (reads devices, stores intent, never acts), visual sync (mirrors
  logical state to presentation, owns no logic).
- **State as children** where the model fits: a state machine whose
  states are component-like children of the entity, one active at a
  time, transitions owned by the root.

## Operating rules

- **Events up, calls down** (full discipline in
  `game-engine-architect-godot-signals`). A component never calls its
  owner and never names its owner's type.
- **Dependencies are injected, not found.** A component that needs a
  sibling receives it as an explicit, typed reference assigned by the
  root at build time. Looking a sibling up by tree position, name, or
  group at runtime is a defect: rearranged trees break it silently.
- **Components are owner-agnostic.** The same health component serves
  a player, an enemy, and a destructible crate. Any component that
  checks what kind of entity it sits on is two components pretending
  to be one.
- **Data is not a component.** Pure data with no behaviour or
  lifecycle is a data record (see
  `game-engine-read-godot-resources`), not a node in the tree.
- **Input components store intent.** They translate devices into a
  per-frame intent record; movement and action components consume
  intent. Nothing reads hardware outside the input component.
- **Lifecycle is honoured.** A component sets up and tears down its
  own connections and registrations; the root does not clean up after
  it.
- **Composition over feature inheritance.** "This enemy also shoots"
  adds a shooting component; it never adds a level to a class tree.

## Review checklist

- [ ] Root holds wiring and routing only; no domain rules.
- [ ] Each component passes the owner-agnostic test.
- [ ] All sibling references injected and typed; none tree-searched.
- [ ] Pure data held as records, not components.
- [ ] Hardware read in exactly one component per entity.
- [ ] New features added as components, not subclasses.

## Outputs

- Artefacts: the entity design - its orchestrator root, the single-responsibility component set with each component's typed public surface, the injected dependencies assigned by the root, and any state-as-children machine.
- Homes: artefacts land in the title or engine tree the job names, beside the scene spec they belong to.
- Formats: composition as inspectable wiring data at the root; pure data held as data records, never as components.
- Verification: the review checklist runs on the design - components owner-agnostic, dependencies injected not found by tree position, input components storing intent only, lifecycle owned by each component.
- Failure output: the god-object residue, tree-position lookup, or owner-aware component named - never an entity passed with domain logic hidden in its root.
