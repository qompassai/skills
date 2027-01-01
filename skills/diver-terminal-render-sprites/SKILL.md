---
name: diver-terminal-render-sprites
description: >-
  Render and animate sprite art inside the estate's terminals
  and nvim: decide the graphics protocol per front-end (kitty /
  ghostty surface route, foot sixel class, Neovide abstain),
  anchor placements to a borderless float never to the cursor,
  transmit art once in filmstrip form and animate by placement
  only, abstain cleanly on bad geometry or non-terminal
  front-ends, and tear down with delete-all. Carries the
  measured numbers that bound each rule from the 2026-12-19
  demo, diagnosis, and surface records. Use whenever a lane
  puts a sprite, image, or animation into a terminal or an
  nvim session. Trigger keywords: terminal sprite, kitty
  graphics, sixel, filmstrip, float anchor, sprite surface,
  terminal animation, diver-terminal-render-sprites.
compatibility: >
  Requires Neovim in a real terminal front-end — kitty 0.51.1 or ghostty 1.4.0 for the kitty-graphics surface route, foot for the sixel class; non-terminal front-ends (Neovide, nested passthrough) abstain by design.
metadata:
  origin_lane: terminal-sprite-gaps-20261219/cure-protocol-skill
  domain: neovim
  language: lua
---

# diver-terminal-render-sprites — terminal-graphics protocol of record

The consolidated protocol knowledge from the 2026-12-19 sprite
programme: three demo iterations, the defect diagnosis (v3.1),
the two productionised cures (v3.2 anchor, v4 player), and the
terminal sprite surface build (ADOPT). Everything here is
measured practice from those records, cited inline; the
records of record are listed at the end and govern where this
skill and a record disagree.

The one-sentence version: **detect the front-end first; if it
can carry graphics at all, transmit one filmstrip once, anchor
it to a float, animate by re-placing source rectangles, and
delete-all on teardown. If it cannot, abstain — emit zero
graphics bytes and leave the editor untouched.**

## 1. The decision procedure (run cold, in this order)

Do not emit a single graphics byte until every check passes.
Abstention is a successful outcome, not a failure: it exits 0,
writes nothing to the tty, opens no float, starts no timers,
and leaves one user-facing note naming the reason.

1. **Is there a tty at all?** If the editor's fd/1 is not a
   terminal — in embedded Neovide it is the msgpack-RPC pipe
   (`/proc/self/fd/1` → `pipe:[…]`) — there is no graphics
   channel. **Abstain** (`no_tty` / `neovide_embedded`). The
   shipped v3 module asserted and died here
   (`cannot open pty pipe:[…]`); abstention is the cure.
2. **Is this a nested passthrough?** Inside a Neovide
   `:terminal` buffer the escape stream's consumer is the
   outer nvim's libvterm, which has no Kitty graphics support
   and discards APC — image payloads can never reach a
   renderer; only plain cursor motions survive, which is
   exactly the Owner-reported "cursor follows her foot"
   defect. `$NVIM` set / nested signature → **abstain**
   (`nested_passthrough`).
3. **Neovide by name?** `vim.g.neovide` (bridge) → **refuse
   by name**: Neovide implements neither kitty image
   placements nor unicode placeholders. Editor left untouched,
   clean exit. (Surface record, Neovide gate.)
4. **Geometry before graphics — TIOCGWINSZ first.** The
   driver runs TIOCGWINSZ on the tty before any graphics
   byte. Not-a-terminal or **0×0 pixel geometry → abstain**:
   0×0 is the non-terminal front-end signature (the nested
   route produced anchor math of
   `-9223372036854775808×… cells` from it). Never divide by
   untrusted geometry. A freshly spawned real terminal also
   reports 0 pixel height for its first milliseconds — wait
   bounded (24 × 125 ms) for sane geometry and grid fit
   before deciding; abstain only on exhaustion.
5. **TERM / TERM_PROGRAM sanity.** A front-end that is not a
   known graphics terminal → abstain (`no_graphics_terminal`).
6. **Grid fit.** The surface requires a grid that fits the
   sprite plus margin (≥ sprite rows + 4 lines, ≥ corridor
   + 2 cols) and refuses by name below that
   (`grid_too_small`). This is a hard safety rule, not
   politeness: a float whose cell extent exceeds the grid
   **wedges nvim** — a 17-row sprite in an 11-row grid
   starved callbacks and exited rc=139. The `fits()` guard
   converts that wedge into a clean abstention (anchor cure,
   proven in real kitty).
7. **Route by front-end** (all checks passed):
   - **kitty 0.51.1 → surface route** (§2–§4). Primary.
   - **ghostty 1.4.0 → surface route**, chunked-PNG
     transmission form (§4). Same protocol, different
     ingestion behaviour — never assume one terminal's
     ingestion rate from another's.
   - **foot → sixel class** (§5), with its measured limits.
     foot has no kitty protocol; sixel is its only channel.
   - **Neovide → abstain** (steps 1–3). No graphics path
     exists in either Neovide route today; detection +
     abstention is the correct behaviour until a
     non-terminal presentation path exists.

## 2. The pty-handle rule

Open the terminal through the **resolved `/proc/self/fd/1`
pty path**. **Never open `/dev/tty`** from a child of foot:
the demos' first modules did, and the handle discipline that
shipped — and every later lane reused — is the fd/1 pty path.
The same rule carries the detection in §1: what fd/1 resolves
to (pty vs pipe) *is* the front-end test.

## 3. Anchoring: float, never cursor

- The Kitty protocol takes a placement's position **from the
  cursor** if you let it. The shipped v3 module did it
  literally — `ESC 7` (save), CUP to the anchor cell, `a=p`,
  `ESC 8` (restore), 10×/second plus on every cursor-move
  re-assert. In any front-end where the graphics payload is
  discarded but cursor motions survive, that stream is the
  *only* visible effect: the cursor chases the sprite's feet.
- **The cure, A/B-proven:** the anchor is a borderless,
  text-empty, non-focusable **float** (a layout object). The
  placement position is read from the float's layout position
  (`win_screenpos`), never from cursor state; travel moves
  the float. In the kitty A/B under scripted cursor abuse
  (cursor 1 → 1677 → 1, plus typing), `placed` tracked the
  float exactly at every snapshot while the float's row never
  moved. The production anchor layer's writer emits **zero
  ESC 7 / ESC 8 / CUP** in its stream, by construction and by
  capture audit (0 over 1.4 MB).
- Derive placement **in cells**. Treat tty pixel geometry as
  untrusted input (see §1 step 4).
- Reposition the float on `VimResized`: a float created on a
  small startup grid does not follow grid growth on its own.
- **Placeholders are NOT ADAPTED.** Unicode placeholders
  (U+10EEEE + diacritics, fg = image id) rendered nothing
  usable on kitty 0.51.1 despite a protocol-shaped
  implementation, and placeholders cannot cycle filmstrip
  source rectangles in any case. The surface driver rejects
  `--mode placeholder`; the bridge refuses it by name. Float
  is the only anchor.

## 4. Transmission: filmstrip, transmit-once, placement-only

The defect this section exists to prevent: **per-frame image
data on the wire is the stutter.** The v3 route retransmitted
a full ~87 KB PNG under one image id every 100 ms tick; the
terminal must base64-decode, PNG-decode, and re-texture under
a live placement, racing its render loop. Measured: nvim
emitted like a metronome (median 100.1 ms) while *displayed*
updates jittered — p95 ~165–170 ms in kitty, ~177–204 ms in
ghostty, max 1,343 ms — and under real session load the write
itself blocked nvim's main loop (draw-call max 3,479 ms in
the shipped log; sustained 8.83 fps against the claimed 9.98).

The proven form:

1. **One filmstrip image carries every frame of every clip**
   (all poses side-by-side; the surface's walk strip is
   4,480×356 px, 16 frames of 280×356). Transmit it **once**:
   PNG, base64, **4 KB chunks**, `q=2`.
2. **Animation is placement-only.** Every tick (~100 ms)
   re-places a source rectangle (`a=p` with x/y/w/h, one
   image id, one placement id, z) — **≈74 B per placement**,
   zero image data after t=0. Frame changes, travel
   (1 cell / 2 ticks), and turns are the same re-place with
   a new source-rect x-offset or cell.
3. **Bulk bytes never transit nvim.** A separate driver
   process writes the strip, once, at startup; nvim↔driver
   is a line socket. Where a writer must live nearer the
   editor, it is a bounded, drain-aware async writer on a
   non-blocking pty fd: a stalled consumer stalls the load,
   never the editor (proven: heartbeat max gap 51.9 ms with
   1.42 MB queued against a non-draining pty; queue bounded
   at one strip).
4. **No `a=f`, ever, from an nvim-hosted writer.** Kitty
   native animation frames **segfault nvim** on this stack
   (kitty 0.51.1, nvim nightly): placed images carrying
   `a=f` frames → rc=139 ~1 s after start, isolated by
   bisect (single frame + `a=a` + travel lives; full `a=f`
   set dies with or without the start command or the travel
   timer). The faulting site is unisolated; the route is
   eliminated, not worked around. The module is kept
   header-marked DO NOT RUN as evidence.
5. **Freeze the spec** (D-1397): the strip's SHA-256 is
   bound into the frozen `sprite-clip/2` spec; the frame
   clock derives from tick count, never wall time; playback
   decisions are a pure function of (spec, anchor, tick) —
   pty twin-run verified 59/59 placements identical, rc 0.

**Surface gate numbers (the form working):** placement
interval median / p95 / max **102 / 103 / 103 ms** (kitty,
n=141) and **102 / 103 / 104 ms** (ghostty, n=140) against a
100 ms clock; wire **1,375,318 B total** (strip 1,364,820 B
once, ≈74 B/place after); keystroke burst median unchanged
(5.08 → 5.15 ms kitty, 5.15 → 5.16 ms ghostty); nvim CPU
~3.6–3.9% of a core, driver ≈ 0; 30/30 poses sampled
distinct on both terminals; teardown clean (§6).

**Ghostty ingestion divergence, and the answer.** The
diagnosis lane's filmstrip prototype blocked **144 s**
ingesting 531 KB-per-image strips in ghostty (~3 ms in
kitty). In the surface's form — one PNG-compressed strip,
4 KB chunks — ghostty was transmitting and animating inside
the normal gate timeline (distinct poses from ~2.5 s). The
block is a property of the transmission *form*, not of
ghostty; **the chunked-PNG filmstrip is the answer of
record on both terminals.** (A second proven ghostty form
exists in the v4 player: 16 per-frame images paced 5 ms,
full set loaded in ~84 ms wall — bounded per-transfer size,
no reliance on ghostty source-rectangle support. The
surface's chunked strip remains the route of record; the
player profile is the fallback if a future ghostty regresses
on strips.)

**Kitty replace and delete semantics (measured, kitty
0.51.1):**

- Retransmitting under **one image id replaces the image in
  place**; re-placing the same (image, placement) pair moves
  it. Replace semantics are the hot path — design around
  them.
- `d=p` is a **cell-intersect delete**, not a placement-id
  delete — using it as one left undeleted trails (v3 dead
  end 1). Placement-id delete is `d=i` with `i=`+`p=`.
- Even so, targeted placement delete (`a=d,d=i,p=`) is a
  **visual no-op** on this kitty. `a=d,d=a` (all placements)
  and `a=d,d=I` (image) are what actually clear.
- `d=a` **inside the scroll-settle path wedged nvim's main
  loop twice** (v3 dead end 2). Deletes belong at startup
  sweep, clip/anchor changes, and teardown — never in the
  scroll handler.
- Consequence, named: **while running, the surface owns the
  terminal's placement namespace.** Another graphics writer
  in the same terminal will fight it.

**Scroll behaviour (surface route):** during active
scrolling the sprite is briefly absent; on settle it
re-places at the anchor. Stability gate: one sprite,
see-through surround, still anchored after 24× Ctrl-E
scroll, cursor abuse, and vsplit + window switch, on both
terminals.

## 5. The sixel class (foot)

foot's channel is sixel, and sixel is a different medium
with its own measured envelope. Rules:

- **Pre-encode frames outside nvim**; the editor writes
  finished sixel strings. Palette ≤ **256 colours on every
  frame** — an early v2 build shipped a 257-colour blink
  frame, one past sixel's last register; snap blink colours
  into the palette and re-verify ≤256 per frame.
- **No alpha.** foot renders a sixel's unpainted pixels as
  an opaque dark panel, not see-through: the sprite occludes
  the text in its box. Crop frames to content so the panel
  stays tight. This is a protocol fact of the medium, not a
  defect to cure in the module.
- **Scroll discipline (the ghost cure).** Sixel images are
  cell-attached; naive re-assert left **triple ghost
  sprites** after scrolling. The proven discipline: drawing
  **pauses while scrolling**; ~160 ms after scrolling
  settles, erase the sprite's column band full-height, force
  a repaint, and redraw. Flicker class: brief blank band
  during active scroll, clean on settle (17 scroll events in
  the v1 run-2 gate, each settled clean).
- **Resize / font zoom:** on `VimResized`, erase the old
  band, re-anchor, repaint, redraw. The sprite keeps its
  absolute pixel size by design — it does not rescale with
  cell size.
- **The pty-handle rule (§2) applies unchanged.**

**Measured envelope (foot/sixel):**

| Class | Frame | Wire/frame | Rate | Draw median | Typing cost |
|---|---|---|---|---|---|
| 128 px idle (v1) | 80×128 content | ~45–46 KB | 12.0 fps sustained | 0.77–1.02 ms | none systematic (burst median 4.71 on vs 4.95 off; max 11.5 ms) |
| Lustria-class (v2) | 216×400, 256 col | ~232 KB | 9.99 fps | 4.70 ms | **real**: burst median 9.30 on vs 5.14 off, max 27.6 ms |
| Kaisa dance 288² | 288×288 | ~80 KB | 12.03 fps sustained | 1.73–2.25 ms | — (nvim CPU ≈ 0.1%) |
| Kaisa dance 448² | 448×448 | ~133 KB | — | — | **CRASH**: nvim segfault mid-animation, death at ~3–15 s, 3 runs |

Read the table as a budget: at ~45 KB/frame the sixel route
is free; at ~232 KB/frame every 100 ms the typing latency is
felt at the 5 ms feed cadence. Size frames to the class, not
to the art's ambitions.

> **Encoder pattern — G-1 cure landed 2026-12-19 (ADOPT).**
> The instability class is isolated and cured. Cause: the
> write pattern shared verbatim by all three demo modules —
> a fresh `ffi.new("char[?]", #s, s)` per frame, initialized
> from distinct large Lua strings at frame rate — detonates
> inside nvim's bundled LuaJIT GC (dmesg fault IPs in GC
> object-list traversal). Alloc-only repro crashes; the
> write target, pty, foot, fd hygiene, and explicit GC are
> all irrelevant. **The proven-safe pattern** (the
> consolidated encoder, primo
> `~/.local/share/pax/sixel-stability-cure-20261219/sixel.lua`,
> hash-identical copy beside the cure record): one reused
> FFI buffer staged with `ffi.copy`, one pty fd from
> `/proc/self/fd/1`, ≤64 KiB chunked partial-write loop.
> Per-frame `ffi.new` allocation from frame strings must
> not be used in any form. No frame-size ceiling is needed
> under the cured pattern at the gated sizes — gate proof:
> 448×448 (~134 KB/frame) for 150.0 s (10× the longest
> observed time-to-death), 1,801 draws, nvim exit 0; and
> 288×288 for 10/10 consecutive clean cycles, exit 0 at
> `qa!`. The exit-139-after-`qa!` symptom (§6) is this same
> class and is cured by the same pattern. An upstream
> report text is filed in the cure record, **not
> submitted** (submission is the Owner's act). Record:
> hatch `~/workspace/terminal-sprite-gaps-20261219/cure-sixel-nvim-stability/RECORD.md`.

## 6. Teardown

- **Surface route:** on stop, `d=a` (delete all placements),
  then `d=I` (delete the image). Verify: zero sprite residue
  in the sprite rect (gate: pixel-diff AE 0), TEARDOWN
  logged, no leftover processes. The surface owns the
  placement namespace while running (§4), so delete-all is
  not rude — it is the contract.
- **Sixel route:** stop, erase the sprite's band, force a
  repaint. Verified clean in v1/v2 (post-close screenshots:
  zero residue, text intact, no orphaned processes). The
  Kaisa 288² erase verified by pixel diff: sprite rect
  *quieter* than an untouched control rect (1.95% vs 5.6%
  changed pixels — ambient UI churn). The exit-139 after
  `qa!` in those runs was the G-1 class (§5 — isolated and
  cured 2026-12-19), not a teardown failure: it fired
  after stop, erase, and report.
- **Abstention needs no teardown** — nothing was emitted.
- Never leave a writer, timer, or driver process behind;
  sweep for orphans as part of the gate, not as cleanup
  afterwards.

## 7. Sprite art production: use sheet-forge

Do not re-roll a sheet pipeline. The ADOPTED production
tool is **sheet-forge** (hatch `~/workspace/sheet-forge/`,
Python/Pillow, CLI + library, manifest computed from the
output pixels). Its classes are the terminal classes of
this skill:

| sheet-forge class | For |
|---|---|
| `sixel-128` | foot sixel, 128 px idle class (v1 envelope) |
| `sixel-lustria` | foot sixel, 384 px-character Lustria class (v2 envelope) |
| `truecolor` | kitty/ghostty filmstrip source frames (v3 class) |
| `partsheet-2048` | 2048² part sheets, 64 px cells, PPU 100 (Maji_Iki class) |

Build with `./sheet-forge build --class <class> …`; gate
later work against the emitted `manifest.json` (size,
content bbox, opaque count, distinct colours, skin/hair tone
counts under the manifest's own printed predicates). For the
surface route, assemble the filmstrip from the frame folder
with the surface converter (`sprite-surface convert`), which
binds the strip hash into the frozen spec (§4). Pipeline
detail lives in sheet-forge's README and class specs — this
skill points; it does not re-describe.

## Records of record

- Surface build (ADOPT; float anchor, filmstrip, abstention,
  delete semantics, gate numbers): hatch
  `~/workspace/terminal-sprite-surface-20261219/RECORD.md`;
  source primo `~/.GH/Qompass/sprite-surface` (local-only,
  unpushed at landing).
- Demo record incl. v3.1 diagnosis (stutter cause, `a=f`
  elimination, filmstrip proof, Neovide mechanism, float
  A/B) and v3.2 / v4 cure addenda: hatch
  `~/workspace/diver-sprite-demo-20261219/RECORD.md`.
- Sixel envelope (Kaisa/Maji_Iki class; 288² PASS, 448²
  crash, exit-139 residual): hatch
  `~/workspace/diver-sprite-demo-majiiki-20261219/RECORD.md`.
- Gap census (G-1…G-12; this skill discharges G-12): hatch
  `~/workspace/terminal-sprite-gaps-20261219/CENSUS.md`.
- G-1 cure (ADOPT 2026-12-19; mechanism + gates + the
  consolidated encoder's discipline — §5): hatch
  `~/workspace/terminal-sprite-gaps-20261219/cure-sixel-nvim-stability/RECORD.md`.
- Sheet production (ADOPT): hatch `~/workspace/sheet-forge/`
  and `~/workspace/terminal-sprite-gaps-20261219/cure-sheet-forge/RECORD.md`.

## Guardrails

- Preconditions: the decision procedure (§1) runs cold, in order, before any graphics byte is emitted — tty present, not a nested passthrough, not Neovide, sane TIOCGWINSZ geometry, a known graphics terminal, and grid fit all confirmed.
- Forbidden: emitting graphics on a failed check; opening /dev/tty from a child of foot (the resolved /proc/self/fd/1 pty path is the only handle); cursor-anchored placements; per-frame image retransmission; `a=f` animation frames from an nvim-hosted writer; unicode-placeholder mode; per-frame `ffi.new` allocation in the sixel encoder.
- Stop conditions: any §1 check fails — abstain cleanly (exit 0, zero graphics bytes, one user-facing note naming the reason); geometry stays 0x0 past the bounded wait; the grid cannot fit the sprite plus margin.
- Owner-escalation acts: none in the render path itself; submitting the upstream LuaJIT report text and publishing the surface source are the Owner's acts, named in the records of record.

## Outputs

- Artefacts: the placed sprite or animation in the terminal (surface route: one filmstrip transmitted once, placement-only animation; sixel route: pre-encoded frames), or a clean abstention with its named reason.
- Homes: the terminal surface itself; gate numbers and captures live in the calling lane's record, not in the editor.
- Formats: kitty graphics APC (4 KB-chunked PNG filmstrip, `q=2`) on kitty/ghostty; sixel strings (≤256 colours per frame, no alpha) on foot.
- Verification: the surface gate numbers of record (placement interval, wire bytes, keystroke-burst cost) and a teardown check — delete-all issued, pixel-diff zero residue in the sprite rect, no leftover writer, timer, or driver processes.
- Failure output: the abstention or teardown finding named with its reason (`no_tty`, `nested_passthrough`, `grid_too_small`, …) — never a partial render presented as success.

