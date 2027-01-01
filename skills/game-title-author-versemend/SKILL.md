---
name: game-title-author-versemend
description: >-
  Author and gate versemend, the fantasy RPG that teaches real
  Tiger Style Lua: the 14-domain curriculum, commission and
  inscription-repair authoring (planting the seam), guild-trial
  gate suites split half validation / half adversarial, the
  three-route interpreter determinism proof (in-process mlua,
  system Lua, LuaJIT strand via jitrunner), and the nine root
  gate scripts. Use when building a versemend domain, writing a
  level/repair/trial, running its gates or proofs, or packaging
  its Android build. Distinct from dev-lua-tiger-style-apply-tiger-style (which
  teaches the agent to write Lua; this skill teaches authoring
  a curriculum that teaches it).
  Trigger keywords: versemend, domain authoring, guild trial,
  inscription repair, strand-proof, selftest, stage1-gates,
  gate2.sh, jitrunner, Spellwright.
compatibility: Requires primo — the NTRanch/versemend repo, a Rust toolchain (Bevy 0.20 host, mlua vendored Lua 5.5.1, jitrunner), the nine root gate scripts run from the repo root against the re-host tree, and Android device drives targeting emulator-5560.
metadata:
  domain: game-development
  language: lua
---

# Versemend — curriculum authoring and determinism proof

Repo `~/app`. A fantasy RPG where you mend a
kingdom's failing magic by **writing real Lua**: commissions
teach one language domain at a time, inscription repairs hand
the player a real program with a seam in it to fix in the
embedded interpreter, and each domain ends in a guild trial.
What is taught is **Tiger Style Lua** (contracts before code,
bounded loops, errors as values). Free on release.

**Status  (README):** in development — Domains 1–2
built and fully gated (**147 checks, zero failures**, identical
proof transcripts across all three routes); Domains 3–14 are
built one at a time, **in curriculum order**. Host: Rust
(Bevy 0.20 shell) + mlua vendored Lua 5.5.1, `host/` crate
(cdylib+rlib); satellites `jitrunner/` and `versemend-tui/`.

**Recorded observation — version-register anomaly (do not
"fix"):** `host/Cargo.toml` carries `versemend 1.0.0` while
`jitrunner` and `versemend-tui` sit at 0.1.0 and there is no
workspace manifest. Under the project two-register rule a title
with 2 of 14 domains built belongs in the development register
(0.x); 1.0.0 is a production-register commitment not yet
earned. Re-versioning is an **user act** — record the anomaly
wherever the version is cited; never silently bump or correct it.

## The 14-domain curriculum

From first values and control flow through tables, closures,
metatables, coroutines, to the C API and embedding. Each domain
is a region of the kingdom with its own master, commissions, and
trial. Level data lives in `host/game/levels.lua`; all other
in-game text in `host/game/content.lua` (one home, so the
sanitization sweep has one throat); reference solutions live in
`host/tests/fixtures.lua`, **never in the game**.

### Level record format (from Domain 1, the worked example)

Each level is data: `id` (`d1l1`), `domain`, `number`, `title`,
`mechanism`, `verb`, `brief` (in-fiction commission text),
`demo` (demonstration cards: title, lines, boxes — watch the
mechanism work once, in the world), `contract` (the exact
signature and return spec, stated before code), `starter` (the
program **with the seam planted** — a draft that does the wrong
thing in exactly the way the lesson targets, with the seam
commented), `provides`, `tests`, and a hint ladder. For every
test, `say` holds the plain words the domain's master speaks
when that test is the first to fail.

### Authoring discipline

1. **Curriculum order is law.** Build domains in sequence; a
   later domain may only use mechanisms earlier domains taught.
2. **The seam is the lesson.** A repair's starter must fail for
   the one reason the level teaches (Domain 1's census counts
   places, not kinds) — not from incidental breakage. If a
   player can pass without learning the mechanism, the seam is
   wrong.
3. **Trial gate suites split half validation / half
   adversarial** — test ids `v*` / `a*`, each with its `say`
   line. Adversarial cases probe the contract's edges (absence
   as a value, `false` as a value, empty input), never trivia.
4. **Contracts before code**, in the level record and in the
   starter's header comment, worded identically.
5. Backlash charges time, never knowledge: a failed gate returns
   the player to the editor with their draft intact and the
   gate's finding spoken — author failure paths to that rule.

## Three-route determinism proof

The title's credibility claim, re-runnable by any pass:

- **Route 1 — in-process:** the host's embedded mlua Lua 5.5.1.
- **Route 2 — system Lua:** the same game under the system
  interpreter.
- **Route 3 — LuaJIT strand:** the two-process strand via
  `versemend-jitrunner` (endgame wing's interpreter).

Host modes: `versemend --selftest` runs the slice's check
harness against this host's platforms and prints the transcript;
`versemend --strand-proof` runs the dual-interpreter proof —
the game's own gate record (game gate `d1l1`) is checksummed on
the in-process spine and must match the strand's record and the
slice's recorded checksum exactly (`host/src/lib.rs`:
`run_selftest`, the strand-proof spine/strand pair). A proof
passes only when transcripts are **identical across routes and
failure count is zero**; a checksum mismatch on any route is a
stop, not a rounding error. The README's 147/0 figure is the
current Domains 1–2 total — re-derive it from a fresh run before
citing it for new work.

## Root gate scripts — the index (repo root, run on the workstation)

The scripts drive a re-host tree (`~/app
versemend-rehost/`; evidence lands in its `evidence/` dir).
Run order follows the pipeline: stage gates → GUI → Android
build → device drives.

| Script | What it gates / does |
| --- | --- |
| `stage1-gates.sh` | Stage 1: host `cargo test`, clippy `-D warnings`, `cargo fmt --check`, release builds of host **and** jitrunner, runner copied beside the host binary |
| `gate2.sh` | Gate 2: fmt + fmt-check, clippy (logged), full `cargo test` (results grepped from log), release build |
| `gui-smoke.sh` | GUI smoke under Xvfb :99 with a null sink (audio silence): 25 s run (rc 124 = timeout kill after a clean run), `FIRST_FRAME_MS`/error/panic scan, then `--screenshot` mode capture |
| `android-build.sh` | Android: release builds for `x86_64-linux-android` and `aarch64-linux-android`, then Gradle `assembleRelease`; prints APK paths + sha256 |
| `rebuild-apk.sh` | Rebuild the APK (Gradle only), install to `emulator-5560`, relaunch, screenshot the title, assert a live PID |
| `ime-rebuild.sh` | IME-focused rebuild: Android-target clippy, both target builds, Gradle assemble, install, clear app data — the keyboard/IME proof build |
| `drive-a.sh` | Android drive part 1: APK badging (aapt2), install, version assert via dumpsys **before** screenshots, launch, title screenshot |
| `drive-e.sh` | Drive part 2: editor reset, keyevent surgery for L1, run its gate; IME shown/hidden checks at each editor transition |
| `drive-full.sh` | Full-loop Android drive + IME proof: fresh launch → title → hub → L1 editor with clipboard-typed solution, screenshots at each station |

Device drives target `emulator-5560` and package
`ai.qompass.versemend`. A drive script's screenshots are
evidence only with its version assert in the same run — never
carry a screenshot from an unverified install.

## Guardrails

- Preconditions: domains are built in curriculum order, one at a time; a later domain uses only mechanisms earlier domains taught; reference solutions live in host/tests/fixtures.lua, never in the game.
- Forbidden: silently bumping or correcting the recorded version-register anomaly (host 1.0.0 vs satellites 0.1.0 — re-versioning is an user act); a repair starter that can be passed without learning the level's mechanism; citing the README's 147/0 figure for new work without re-deriving it from a fresh run.
- Stop conditions: a checksum mismatch on any of the three determinism routes, or any non-zero failure count — a proof mismatch is a stop, not a rounding error; a drive screenshot without its version assert in the same run is not evidence.
- user-escalation: re-versioning, release and Android packaging verdicts, and play verdicts are the user's acts.

## Outputs

- Artefacts: authored domains in curriculum order — level records in host/game/levels.lua, in-game text in host/game/content.lua, reference solutions in host/tests/fixtures.lua, and guild-trial suites split half validation (v*) / half adversarial (a*), each test with its `say` line.
- Homes: the NTRanch/versemend repo on primo; gate evidence lands in the re-host tree's evidence/ dir.
- Formats: the level record format of record (id, domain, number, title, mechanism, verb, brief, demo, contract, starter with the seam planted, provides, tests, hint ladder).
- Verification: the three-route determinism proof (identical transcripts, zero failures across in-process mlua, system Lua, and the LuaJIT strand) and the nine root gate scripts in pipeline order, cited by their own output.
- Failure output: the failing gate's finding spoken in-fiction (backlash charges time, never knowledge) and the lane-side stop recorded — never a silently corrected version register or a rounded checksum.
