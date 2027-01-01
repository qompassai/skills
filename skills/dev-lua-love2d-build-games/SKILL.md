---
name: dev-lua-love2d-build-games
description: >-
  Build LÖVE 11.5 games in Tiger Style Lua: the callback model
  (love.load/update/draw), conf.lua done right, the 20-module
  inventory, sandboxed love.filesystem, 0-1 float colours, and .love
  packaging and fused distribution. Use when writing, reviewing, or
  packaging LÖVE/love2d Lua. Trigger keywords: LÖVE, love2d, love.load,
  love.update, love.draw, conf.lua, .love file.
compatibility: >
  Requires LÖVE 11.5 (the shipped stable taught here; 12.0 APIs are not taught) running Lua 5.1 via LuaJIT, a project folder or .love archive with main.lua and conf.lua at its root, and the Tiger Style Lua guide for style gates. Behaviour is proven under the LÖVE runtime itself, not a substitute runtime.
metadata:
  origin_lane: lua-skills-set-20261218
  domain: game-development
  language: lua
---

# LÖVE Lua — 11.5, callback-driven, Tiger Style

One job: LÖVE (love2d.org, zlib/libpng licence) games written
against the shipped runtime — **11.5 is current stable; 12.0 is in
development and its APIs (SDL3/Vulkan/Metal) are not taught here**.
The runtime is **Lua 5.1 via LuaJIT**: write 5.1-compatible code (no
integer division, no native bitwise operators; LuaJIT `bit` where
needed). All Lua follows the Tiger Style Lua guide
(`dev-lua-tiger-style-apply-tiger-style`): bounded work, explicit state, named
constants for capacities — and in a frame loop, "bounded" includes
per-frame allocation discipline (guide §15, §16).

Note the estate already holds diver-side love2d topic skills
(basics, graphics, audio, physics, input, distribute, platforms,
scaffold) under the diver repo's `skills/lua/tiger-style-lua/`. This
skill is the estate-level orientation and the version/correctness
contract; reach for those for per-module depth.

## The model — LÖVE calls you

- A game is a folder (or `.love` archive) whose root holds
  `main.lua`. You define callbacks; LÖVE invokes them, all on the
  main thread. There is no scene graph, entity system, editor, or UI
  toolkit — structure is your own Lua modules, and inventing engine
  APIs that do not exist is the classic failure here.

- The three that matter first: `love.load()` (exactly once — one-time
  setup and asset loading), `love.update(dt)` (simulation; `dt` is
  seconds since the last frame, so all motion is `speed * dt`),
  `love.draw()` (rendering only — no state mutation).

- Discrete input goes in event callbacks (`love.keypressed(key,
  scancode, isrepeat)`, `love.mousepressed`, `love.touchpressed`);
  held-state input is polled in `love.update`
  (`love.keyboard.isDown(...)`). Mixing the two up is a named defect.

- `love.run` is itself a callback holding the main loop; override it
  only for custom timing or a fixed step, and say why in a comment.

- Guard version assumptions in code: `love.getVersion()` /
  `love.isVersionCompatible()` exist precisely so a game can refuse
  the wrong runtime instead of misbehaving.

## conf.lua — the pre-boot file

- `conf.lua` runs **before the LÖVE modules load** and must live in
  its own file: defining `love.conf` inside `main.lua` silently does
  nothing, because the initialisation it configures already happened.

- Set `t.identity` (the save-directory **name**, never a path),
  `t.version`, window fields under `t.window.*`, and disable unused
  modules with `t.modules.<name> = false` for release builds
  (`love.filesystem` and `love.data` cannot be disabled;
  `love.graphics` requires `love.window`). `vsync` is numeric since
  11.0 (1 on / 0 off / -1 adaptive).

## Modules and the traps that bite

- The 20 modules: audio, data, event, filesystem, font, graphics,
  image, joystick, keyboard, math, mouse, physics (Box2D), sound,
  system, thread, timer, touch, video, window — plus bundled
  lua-enet, socket, utf8. `love.sound` decodes; `love.audio` plays.
  `love.thread` runs real threads, each with a **separate Lua
  state** — data crosses via channels, never shared tables.

- **Colours are 0–1 floats in 11.x.** Pre-11.0 code used 0–255; that
  is the single most common porting bug. Convert byte values with
  `love.math.colorFromBytes()`.

- `love.filesystem` is sandboxed (PhysFS): reads come from the game
  source; writes go only to the per-game save directory named by
  `t.identity`. Code that assumes arbitrary host paths is wrong by
  construction. `love.errhand` is gone — the 11.0+ name is
  `love.errorhandler`.

## Packaging and distribution

- `.love`: zip the **contents** of the game folder — `main.lua` at
  the zip root, not the folder itself — and rename to `.love`. Run
  with `love .` or `love game.love`.

- Fused builds: append the `.love` to the love executable (Windows:
  `copy /b love.exe+game.love game.exe`, ship LÖVE's DLLs beside
  it); macOS: `game.love` into `love.app/Contents/Resources/` plus
  `Info.plist` edits; Android: the game embedded in the LÖVE APK
  project (11.4+ layout: loose files in `assets/`).

- Teach the caveat plainly: a `.love` is a plain zip — **source is
  trivially extractable; there is no built-in code protection**. Do
  not ship secrets or licence checks that assume otherwise.

## Companions

- `dev-lua-tiger-style-apply-tiger-style` — the governing style.
- `dev-lua-luacats-write-contracts` — annotation and LuaLS gating; LÖVE
  trees set `runtime.version = "LuaJIT"` and load LÖVE definitions
  via `workspace.library`.
- `game-authoring-author-cubism-inochi2d`, `game-authoring-author-animation` —
  estate 2D character/animation work that feeds LÖVE titles.

## Guardrails

- Preconditions: the target is a LÖVE 11.5 project (folder or .love archive) and the runtime version is pinned from conf.lua before any code is written or judged.
- Forbidden: inventing engine APIs LÖVE does not have (no scene graph, entity system, editor, or UI toolkit exists to call); teaching or using 12.0 APIs; integer division or native bitwise operators in 5.1/LuaJIT code.
- Stop conditions: the runtime is not 11.5, conf.lua cannot be pinned, or a frame-loop change cannot be bounded — name the gap instead of shipping an unbounded or wrong-version build.
- Owner-escalation acts: starting an estate title in LÖVE (a host ruling for that title), and republishing or re-binding a project under new names — both are the Owner's acts.

## Outputs

- Artefacts: the LÖVE project code (callbacks, conf.lua, modules) and its packaged form: the .love archive and any fused distribution the brief calls for.
- Homes: the project folder the brief names (the .love root holds main.lua and conf.lua); packaged artefacts at the paths the brief names.
- Formats: Lua 5.1-compatible source (LuaJIT bit where needed), 0-1 float colours, sandboxed love.filesystem paths; .love as a zip-shaped archive with the game root at its top level.
- Verification: the game runs under LÖVE 11.5 with the pinned conf.lua, the callback model exercised (load/update/draw), and the packaged archive launched as shipped — not only the loose folder.
- Failure output: the failing callback, version mismatch, or packaging step named with its output — never a build described as packaged on a partial pass.
