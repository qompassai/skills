---
name: game-2d-enforce-palette-budgets
description: >-
  Enforce a sprite set's palette budget from the actual pixels:
  count distinct tones per hue family (neutrals separated, alpha
  handled by rule), compare against the frozen spec's ceilings —
  SoulQuest discipline 4-6 tones per hue refinery
  ceiling at most 3 tones per hue family — refuse over-budget
  sprites by name, and remap only through the deterministic remap
  route with the output hash re-verified. Use when a sprite, sheet
  or set claims a palette discipline, when colours have crept
  during drawing or generation, or when a set is being prepared
  for assembly and its palette has never been counted. Trigger
  keywords: palette budget, tones per hue, palette enforcement,
  colour count, palette remap gate, over-budget sprite, hue family.
---

# Enforce palette budgets — count the tones, refuse the creep

Pixel-art shading discipline is a counting discipline. SoulQuest
holds roughly 4-6 tones per hue family across 679 sprites; the
the reference game refinery form holds at most 3. Those numbers survive
only if something counts them: left to the drawing process, every
anti-aliased edge and every "just one more highlight" adds a tone,
and the set drifts from flat-shaded to muddy without any single
frame looking wrong. This skill is the counter.

The project already owns a deterministic remap
(`ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-art-media`,
`remap_palette` — eval-proven, output hash is its verification).
Remap is not enforcement: it will happily map a sprite onto a
40-colour palette. This skill supplies the missing half — the
budget, the count, and the refusal.

## 1. Definitions (no counting without them)

- **Tone** — one distinct RGB colour at full opacity in the
  rendered pixels, counted from the file reloaded from disk.
  In-memory colour lists never count (§5).
- **Hue family** — a 30-degree sector of the HSV hue circle,
  named by its centre hue (red, orange, yellow, green, cyan,
  blue, violet, magenta and the four intermediates). A colour
  belongs to exactly one family, by its hue angle.
- **Neutral** — saturation below 0.12 or value below 0.08:
  greys, near-blacks and near-whites. Neutrals are counted as
  one shared neutral family, never as hue tones — an outline
  colour must not eat the dress's budget.
- **Declared neutral ramp** — a tone that belongs to a neutral
  ramp declared in the frozen spec (the spec's declared neutral
  tones) counts as a neutral, regardless of its HSV
  coordinates. Declaration beats measurement: a near-black ink
  the spec declares neutral (e.g. #171a21, saturation 0.303)
  is a neutral, not a blue-family tone. Only declared tones
  get this treatment — an undeclared colour is classified by
  the HSV rule alone.
- **Alpha rule** — fully transparent pixels are excluded.
  Semi-transparent pixels are counted separately and reported;
  a sprite with semi-transparent interior pixels is not flat
  pixel art and fails PB-4 regardless of its tone counts.

## 2. Budgets (declared in the spec, enforced here)

| Form | Ceiling per hue family | Floor | Source |
|---|---|---|---|
| SoulQuest discipline | 6 tones | 4 for a hero's main families | census  |
| the reference game refinery form | 3 tones | 2 | trial palette discipline |
| Skin (both forms) | 2 tones | 2 | worked sets  |
| Accent (both forms) | 1-2 tones | 1 | one accent hue, deliberately |
| Neutrals | 3 tones shared | 1 | outline / mid / paper |

The frozen spec (`game-2d-specify-sprite-sets`) declares the
budget per set; this skill enforces the declared budget, and
refuses to gate a set whose spec declares none (PB-1). Where the
spec is silent on a family the table's form row governs.

## 3. The count

1. Reload the sprite or sheet from disk. Split sheets into frames
   by the assembly manifest before counting per-role budgets
   (a whole-sheet count hides a single over-budget role).
2. For every opaque pixel, compute hue, saturation, value;
   assign family or neutral per §1.
3. Report, per role and per family: distinct tones, the tone
   list, and pass/fail against the ceiling.
4. Report the semi-transparent count separately, always — a
   zero is a finding, not an omission.

Worked example (the programme's construction proof): a 32x48
refinery worker — skin 2 tones, hair 3, dress ramp 3 in its hue
family, accent 1, neutrals 2 — passes the the reference game ceiling of 3.
The same worker with a 4-step dress gradient and a 2-step accent
fails at the dress family (4 > 3), and the failure names the
family and the four tones, not "palette too rich".

## 4. Remap — the only cure route

An over-budget sprite is cured by remap, never by hand-repainting
individual pixels (a hand cure is uncountable and unreproducible):

1. Build the target palette from the spec's ramps: per family,
   the declared tones (shadow / base / light steps), not a fresh
   clustering of the offending sprite — clustering ratifies the
   creep.
2. Remap through the deterministic route (fathom
   `remap_palette`, nearest mode, explicit palette), or an
   project-local nearest-tone mapper whose algorithm is named in
   the record.
3. Re-verify: output SHA-256 recomputed from the written file;
   mapped/unmapped counts read mode-aware (nearest counts
   already-member pixels as unmapped — the ART-F1 finding);
   then re-run §3's count on the remapped output. The remap is
   done when the count passes, not when the tool returns.
4. Twin-render rule: remapping the same input with the same
   palette twice gives byte-identical output, or the route is
   not deterministic and the cure is void.

## 5. Verification doctrine

- Counts are computed from bytes reloaded from disk after the
  write (the project's artefact-verification rule): write, reload,
  count the reloaded bytes.
- Sentinel pair before a gating run: one fixture sprite at
  budget (must pass) and one planted over-budget sprite — a
  7-tone single-hue gradient block (must fail, naming the
  family). If the planted failure passes, the run is void.
- A palette pass is a numeric floor. It says the set is inside
  its discipline; it never says the set is good. Keeper quality
  is the user's eye (`game-2d-prepare-keeper-gates`).

## 6. Failure classes

- **PB-1 Ungated set** — no budget declared in the spec; this
  skill refuses and routes back to the spec skill.
- **PB-2 Anti-alias creep** — edge pixels mint dozens of
  singleton tones. Cure is remap or redraw at the grid, never a
  tolerance wide enough to absorb them.
- **PB-3 Singleton laundering** — merging near-identical tones
  by an unnamed tolerance until the count passes. Any tolerance
  is named in the record with its value, or the count is exact.
- **PB-4 Alpha bleed** — semi-transparent interior pixels;
  the sprite is not flat art whatever its counts say.
- **PB-5 Cluster ratification** — target palette derived from
  the offending sprite's own clusters, baking the creep in.
- **PB-6 Sheet-level averaging** — counting a whole sheet to
  hide one over-budget role.

## 7. Boundary and per-org application

Upstream: the budget is declared by
`game-2d-specify-sprite-sets`. Downstream: only in-budget frames
go to `game-2d-assemble-sprite-sheets`. Census and remap tooling
 is the fathom art/media skill; this skill owns the
budget semantics, not the tools. The Aseprite pipeline's
`ramp_walk@1` (see `dev-lua-aseprite-apply-tiger-style`) is the
in-.aseprite annex for stepping pixels along a declared ramp —
it is not a second budget route: the budget verdict always comes
from §3's count, whichever mapper moved the pixels.

- **the tool :** the reference game ceilings — at most 3 tones per
  hue family, skin 2, accent 1.
- **phlow visualizer + lumen (Qompass):** SoulQuest discipline —
  4-6 tones per hue family, hero families at the 4-tone floor
  or above.
The counting code does not change between orgs; the declared
budget in each set's spec does.
