# Game building & studio workflow — SFW scope skill catalog

Derived artefact of the fleet skill census — regenerate, never hand-edit.
Category intent: building games: levels, game feel, UI motion, engines, studio epic/story workflow, playtests

## dev-rust-bevy-work-on
Work on Bevy 0.20.1 game scenes in the project shape: a framework-free core crate holding the domain store, and a surface crate that alone…
— keys: ecs, plugin, resource, app, system, 0.20.1, minimalplugins · also in: character-animation

## design-drift-check
Deterministic drift checking for project UI: a surface is checked against its own design lock and token system, and findings are tiered must…
— keys: checker, must, skill, broom-design, creep, dsh, generic-default

## design-lock-write
Direction-before-code for project UI surfaces (Slint apps, qompass.ai web, editor surfaces): classify the surface, set bounded design…
— keys: surface, surfaces, allowances, direction-before-code, redesigning, token-layer, ad-design-engine

## game-title-develop-desperado
Work on Desperado, the Godot 4.7 space-western arena-duel jam title for GitHub Game Off 2026: its headless gates (tests/selftest.gd…
— keys: gen, 2026, forma, jam, selftest.gd, smoke.gd, plates

## game-scene-build-dream-transitions
Move between scenes like a dream: particle-bloom opens, cross-dissolves through light or particle wash, iris wipes, match-cuts on motion…
— keys: 2d-to-3d, art-shift, crafted, cross-dissolves, match-cuts, menu-to-game, particle-bloom

## game-engine-capture-traps
Use when capturing deterministic screenshots or video from a Godot or Bevy game, when a Godot scene builds cleanly but nodes, properties,…
— keys: loop, godot, bevy, silent, slice, failure, frame · also in: character-animation, media-production

## game-env-build-environments
Build game backgrounds/environments through Route E (env-plate/1): lock a palette + light + framing record first (env-lock/1), build the…
— keys: plate, light, bg-unify-1, env-lock, route, background, living · also in: character-animation

## ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games
Call fathom's game-extract lane: the clean-room reverse-engineering MCP's census and extraction tools for shipped game trees — Unity…
— keys: census, moc, moc3, cubism, tools, unity, config · also in: extraction-corpus

## dev-rust-frameworks-choose
Choose the project framework surface for a new Rust build and start it in the project shape: a decision table over the 25 code-frameworks…
— keys: criteria, build, skills, service, app, rust, new · also in: character-animation

## dev-rust-fyrox-work-on
Work on Fyrox 1.0.1 game scenes in the project shape: a framework-free core crate holding the domain store, and a surface crate that alone…
— keys: scene, plugin, graph, 1.0.1, store, trait, node · also in: character-animation

## game-motion-add-game-feel-juice
Add game-feel juice that makes 2D animation feel detailed and alive: the eight cheap techniques — anticipation, overshoot, particles,…
— keys: 200, detailed, game-feel, overshoot, particles, techniques, tumbling · also in: character-animation

## game-re-intake
Intake studied games into the NTRanch RE tree on primo: hash-before-extract into one per-game directory per title, a manifest line per job,…
— keys: downloads, tree, engine, pairs, directory, extraction, title · also in: extraction-corpus

## game-production-game-lessons-harvest
Harvest a game in active production into the project's existing MCPs: census the game's codified tools and lessons ledger, decompose each…
— keys: mcps, label, item, existing, host, names, production · also in: fleet-members

## game-engine-compose-godot-entities
Entity composition discipline for ardor/torogao/lumen authoring: an entity is an orchestrator root plus single-responsibility components…
— keys: component, entity, orchestrator, velocity, health, components, down

## game-engine-build-godot-party-game
Party / minigame-collection template for ardor and boudoir: minigames as data definitions, tournament state held outside minigame scenes, a…
— keys: minigame, 1v3, tournament, player, router, dynamic, input

## game-engine-build-godot-survival-game
Survival-genre template for ardor and boudoir: activity-scaled needs decay with gradual (never instant) starvation consequences, tiered…
— keys: recipe, crafting, decay, discovery, safe, tool, needs

## game-engine-build-godot-tower-defense
Tower-defense template for ardor and boudoir: waves as data, towers as small state machines with named targeting priorities (first, last,…
— keys: targeting, interest, mazing, prediction, lead, wave, progress

## ai-mcp-mcp-skill-over-mcp-async-build-godot-scenes
Build scenes from a written spec, never by improvisation: draft the node/entity tree first, create the container, add children in order,…
— keys: spec, node, add, create, written, tree, agent-built · also in: fleet-members

## game-engine-optimize-godot-performance
The project performance skill: profile before optimising, name the bottleneck class (CPU logic, physics, draw calls, memory, load hitches),…
— keys: bottleneck, pooling, staggered, budget, draw, calls, batched · also in: character-animation

## game-engine-read-godot-resources
Read and lower Godot Resource data in project terms: shared (flyweight) definitions versus per-instance copies, local-to-scene duplication,…
— keys: flyweight, .tres, nested, shared, project, copies, duplication · also in: extraction-corpus, character-animation

## game-engine-author-godot-shaders
Portable shader-effect recipes rewritten for the project's WGSL/GLSL surfaces: alpha-scissor and alpha-hash dissolve, per-instance hit-flash…
— keys: hit-flash, sway, triplanar, dissolve, screen-space, wind, alpha · also in: character-animation

## game-engine-architect-godot-signals
Typed-event discipline for Godot-shaped systems and for the project's shared event-graph work (G5): signals travel up, calls travel down,…
— keys: event, connections, deferred, travel, connect, down, buses

## game-design-apply-hotel-tales-grammar
Apply the Hotel Tales visual grammar as MoonDeep's whole-game art direction: painterly airbrushed anime rendering, glossy skin highlights,…
— keys: warm, register, moondeep, art, cross-section, dollhouse, duality · also in: character-animation

## design-ui-motion-audit
Read-only audit of UI motion on Slint surfaces (torogao apps, MoonDeep mobile, rig editor, workbench) that emits brief-grade execution…
— keys: audit, animate, should, measure, slint, frame, what · also in: character-animation

## media-topography-build
Dressed data surfaces from one reproducible height field: thin elevation contours (marching-triangles line extraction or the GPU…
— keys: relief, contours, dressed, seismic, height, wave, surfaces · also in: character-animation

## game-design-construct-level
Construct a playable level from pieces, across media: blockout/greybox first, then modular-kit assembly, tiles + tilemaps + collision,…
— keys: dressing, collision, bounds, greybox, 2.5d, pieces, playable · also in: character-animation

## ai-mcp-mcp-skill-over-mcp-async-drive-lumen
Drive lumen, the project's SFW game engine and torogao's SFW sibling, from its /opt install: the lumen MCP face, lumen-factory, the GeoFunc…
— keys: geofunc, opt, lumen-factory, probe, sfw, host-state, lumen-policy · also in: character-animation

## ai-mcp-mcp-skill-over-mcp-async-drive-lumen-pipes
Drive the Qompass lane's content pipelines homed in lumen — genesis, canon census, content graphs, keeper chains, determinism+ship — on…
— keys: content, freeze, qompass, checking, describe, determinism+ship, engine-era · also in: fleet-members

## ai-mcp-mcp-skill-async-develop-meister
Work on Meister, the Qompass lane's SFW game-maker MCP server (ai.qompass/meister): project spine above lumen — scaffold, canon, authored…
— keys: sfw, handoff, ai.qompass, canon, spine, lumen, project · also in: fleet-members

## game-re-modder-recon
Reconnaissance before extraction: a short, written recon loop that fingerprints an unfamiliar game (install layout, engine and version,…
— keys: per-engine, unfamiliar, ends, notes, plan, extraction, written · also in: extraction-corpus

## game-authoring-run-opentoonz-host
Run OpenToonz as a hosted engine for the project: the host driver of record renders on the DISPLAY route by default (driver-managed private…
— keys: hosted, driver, render, xcb, xvfb, route, offscreen · also in: character-animation

## media-particles-dissolve
A surface breaks into grains around a brush point and reassembles when the brush leaves: area-weighted surface sampling (cumulative area…
— keys: brush, grains, erosion, sampling, specimen, picking, solid · also in: character-animation
