---
name: game-engine-build-godot-party-game
description: >-
  Party / minigame-collection template for the engine and the tool: minigames
  as data definitions, tournament state held outside minigame scenes,
  a dynamic input router that maps physical devices to player slots at
  runtime (joins and dropouts handled as events), standardised controls
  across every minigame, one-sentence instruction screens, 1v3
  asymmetric balance, and per-player viewports for split-screen. Use
  when scaffolding a minigame collection or a local-multiplayer party
  title. Trigger keywords: party game, minigame, local multiplayer,
  dynamic input router, player join, dropout, 1v3, tournament scoring,
  split-screen.
license: Apache-2.0
metadata:
  domain: game-development
---

# Genre Template — Party / Minigame Collection

## Source

Adapted in the project's own words from the `godot-genre-party` skill
in the the workstation Godot skills pack (`~/.godot/skills` on
the workstation, a the workstation path), reviewed in the authoring machine
`records/` (CENSUS.md, verdict
ADAPT-AS-SKILL, rank (c)5, first item of the genre/loop tranche).
Licence: none found anywhere in the source pack; treated as most
permissive under the project NO-LICENCE standard; the terms ledger records "licence: none found". No source
prose or code copied. the tool link: this template is a candidate
catalogue pattern — register it in the tool when a title adopts it.

## The loop

Lobby (join, pick identity) → meta layer (board or vote) → short
minigame (roughly 30 s – 2 min) → scoring → repeat until a round or
score limit ends the tournament.

## Architecture

- **Minigame as data.** Each minigame is a definition record: title,
  scene reference, one-sentence instruction, player-count range,
  team shape (free-for-all / 2v2 / 1v3), thumbnail. The collection is
  a table of these records; adding a minigame is adding a record plus
  a scene, never editing the manager.
- **Tournament state lives outside minigames.** Scores, round count,
  player identities and device assignments sit in a session-level
  holder that survives scene changes. A minigame receives the player
  table at start and returns a results record at end; it stores
  nothing between rounds.
- **Dynamic input router.** Physical devices map to player slots at
  runtime. Joining is an event: a button press on an unassigned
  device claims the next free slot. Nothing is hardcoded to a device
  index, and no per-player action sets are baked into the input map —
  the router translates device input into the slot's standard
  actions.
- **Dropout is a state, not a disappearance.** A disconnected device
  pauses or AI-covers its slot per the title's ruling; the slot and
  its score persist for reconnection.
- **Standard controls across all minigames.** One confirm action, one
  cancel action, one movement idiom, everywhere. A minigame that
  needs a special verb maps it onto the standard set and says so on
  its instruction screen.
- **Instructions are one sentence plus a loop.** A short looping
  demonstration and a single sentence ("Mash confirm to climb!") —
  never a text page. Loading for the minigame happens behind this
  screen.

## Balance and presentation rules

- **1v3 asymmetry is compensated, never cosmetic.** The solo side gets
  real mechanical advantage (stronger abilities, more health, wider
  information); the trio's advantage is numbers and coordination.
- **Handicaps are explicit and opt-in** (speed or score modifiers for
  trailing players), visible to the table, so competition stays
  social instead of quietly rigged.
- **Split-screen is per-player viewports** over one shared world
  where the design allows it, each with its own UI layer; layout is
  container-driven, never hand-sized. Shared-screen titles use a
  group camera that frames all players instead.
- **Gamepad focus is designed.** Every menu reachable by pad has
  explicit focus and neighbours; a mouse-only menu in a party title
  is a defect.
- **Minigames stay light.** Assets per minigame are small enough that
  transitions never become downtime; heavy content preloads during
  the instruction screen.

## Review checklist

- [ ] Minigames defined as data records; manager untouched by additions.
- [ ] Tournament state outside minigame scenes; results returned as records.
- [ ] No hardcoded device indices; join/dropout handled as events.
- [ ] Control standard identical across minigames and stated per game.
- [ ] 1v3 compensation mechanical and playtest-noted.
- [ ] Instruction screens: one sentence plus a looping demo.

## Guardrails

- Preconditions: the collection's player-count range, team shapes, and tournament shape are named before any minigame is scaffolded, and the minigame is defined as a data record first.
- Forbidden: hardcoding a device index or a per-player action set into the input map; storing tournament state inside a minigame scene; an instruction screen longer than one sentence plus its looping demo.
- Stop conditions: a minigame cannot return its results as a record, or a menu is unreachable by gamepad focus - the scaffold stops at that minigame with the defect named.
- user-escalation acts: none by default; registering the template as a boudoir catalogue pattern when a title adopts it is a programme act.

## Outputs

- Artefacts: the party-game scaffold - the minigame definition table, the session-level tournament holder, the dynamic input router, and the standard control set stated per minigame.
- Homes: artefacts land in the title's own tree (ardor or boudoir) at the home the job names.
- Formats: minigames as data definition records (title, scene reference, one-sentence instruction, player-count range, team shape, thumbnail); results returned as records.
- Verification: the review checklist runs on the scaffold - manager untouched by additions, join and dropout handled as events, 1v3 compensation mechanical and playtest-noted.
- Failure output: the checklist item that failed named - never a collection passed with state hidden inside a minigame.
