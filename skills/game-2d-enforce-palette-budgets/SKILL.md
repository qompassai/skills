---
name: game-2d-enforce-palette-budgets
description: >-
  Enforce a sprite set's palette budget from the actual pixels:
  count distinct tones per hue family (neutrals separated, alpha
  handled by rule), compare against the frozen spec's ceilings —
  class bands struck from shipped-work measurement (overworld at
  most 4 tones per hue, hero at most 8, Vesper Isles refinery
  workers at most 3) — refuse over-budget
  sprites by name, and remap only through the deterministic remap
  route with the output hash re-verified. Use when a sprite, sheet
  or set claims a palette discipline, when colours have crept
  during drawing or generation, or when a set is being prepared
  for assembly and its palette has never been counted. Trigger
  keywords: palette budget, tones per hue, palette enforcement,
  colour count, palette remap gate, over-budget sprite, hue family.
metadata:
  category: game-2d
  content_label: sfw
  phi_handling: none
  origin_lane: shameless-pixel-skills-20261220
---

# Enforce palette budgets — count the tones, refuse the creep

Pixel-art shading discipline is a counting discipline. SoulQuest
holds class-dependent tone counts across its 2,218 sprites —
about 3 per hue family at overworld scale, 7-12 in its hero
classes; the Vesper Isles refinery form holds at most 3. Those
numbers survive
only if something counts them: left to the drawing process, every
anti-aliased edge and every "just one more highlight" adds a tone,
and the set drifts from flat-shaded to muddy without any single
frame looking wrong. This skill is the counter.

The estate already owns a deterministic remap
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
  **Sector phase is pinned (2026-12-20, process-gauge finding
  F1):** sectors are CENTRE-OFFSET — family index =
  `int(((hue_deg + 15) mod 360) // 30)`, so family centres sit
  at 0°, 30°, 60°, … and boundaries at 15°, 45°, 75°, …; a hue
  exactly on a boundary belongs to the higher sector, per the
  formula. Edge-aligned sectors (boundaries at 0°/30°/…) are a
  different ruler and must never be used: the two phases
  disagree on boundary hues (a pale gold at 44.6° is yellow
  under the pinned phase, orange under the other), and a count
  made under the wrong phase is void. Every counter in the
  estate uses the formula above, verbatim.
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
- **Declared-set exclusion (pixel-side procedure, pinned
  2026-12-20, process-gauge finding F2)** — before any family
  counting, the declared skin tones, declared accent tones and
  declared neutral-ramp tones named in the frozen spec are
  removed from the pixel set; family counts are computed on
  what remains. The removed tones are reported in their own
  bookkeeping rows (§3), never inside a family count. A count
  that skips this exclusion is not comparable to one that
  applies it — cross-source comparisons must state that this
  procedure was used, and a counter that cannot apply it (a
  bare pixel census of foreign art) reports its numbers as
  non-excluded and never mixes the two forms in one table.
- **Skin tones are bookkeeping, never measurement (pinned
  2026-12-20, process-gauge finding F3)** — a set's skin tone
  count is the number of distinct tones in the spec's declared
  skin set that actually appear in the rendered pixels. It is
  read off the declaration, not detected in the pixels. The
  HSV skin wedge (0.02 ≤ h ≤ 0.11, 0.12 ≤ s ≤ 0.82,
  0.28 ≤ v ≤ 0.99) is RETIRED as a measuring instrument: it
  over-fires on brown/orange palettes (a worker's wood tones
  score 7 wedge "skin" tones; a painted asset scores 1,516)
  and under-fires on pale skin. No report may present a wedge
  count as a skin tone count, in either direction.
- **Alpha rule** — fully transparent pixels are excluded.
  Semi-transparent pixels are counted separately and reported;
  a sprite with semi-transparent interior pixels is not flat
  pixel art and fails PB-4 regardless of its tone counts.

## 2. Budgets (declared in the spec, enforced here)

| Class | Ceiling per hue family | Source |
|---|---|---|
| Overworld / NPC class | 4 tones | shipped max-family ~3 (SoulQuest overworld sample) |
| Hero class | 8 tones | shipped hero max-family 7-12 (SoulQuest sample); ceiling struck at the band's disciplined end |
| Vesper refinery form (workers) | 3 tones | trial palette discipline (unchanged) |
| Skin (all classes) | 2 tones, bookkeeping count (§1) | shipped sprite-class skin 2-4; budget sits inside it |
| Accent (all classes) | 1-2 tones | one accent hue, deliberately |
| Neutrals | 3 tones shared | outline / mid / paper |

> **Struck 2026-12-20 (Owner ruling adopting the process
> gauge):** the former single "SoulQuest discipline" row —
> ceiling 6, floor 4 — is withdrawn. It was class-blind and
> rested on a census the gauge refuted (679 sprites, 4-6 tones
> as a title-wide figure); measured shipped work is
> class-dependent (overworld ~3, hero 7-12, Agnietta flat
> subset median 6 / p90 22), so the ceiling is now struck per
> class. Evidence: process gauge
> (`process-gauge-20261220/GAUGE.md` §3-§4, axis A1/A2).

The frozen spec (`game-2d-specify-sprite-sets`) declares the
budget per set; this skill enforces the declared budget, and
refuses to gate a set whose spec declares none (PB-1). Where the
spec is silent on a family the table's form row governs.

**Scope (added 2026-12-20, capability loop Decision D-2):**
these ceilings govern SPRITE-DISCIPLINE classes — art drawn on
a pixel grid under a declared palette. Painted /
illustration-class assets (PGMMV painted sets, illustration
references) are OUT OF SCOPE for tone ceilings: measured
shipped painted work runs to a p90 of 22 tones per family
(Agnietta flat subset, median 6), so a ceiling struck for it
would either fail shipped work or mean nothing. That class's
palette discipline is structural and is measured by the keeper
gates' ramp hue-shift (M2) and detail density (M3) rows
(`game-2d-prepare-keeper-gates` §1a), not by counting tones. A
set that mixes classes declares its budget per class part, and
each part is counted under its own rule.

## 3. The count

1. Reload the sprite or sheet from disk. Split sheets into frames
   by the assembly manifest before counting per-role budgets
   (a whole-sheet count hides a single over-budget role).
2. Apply the declared-set exclusion (§1): remove declared
   skin, accent and neutral-ramp tones from the pixel set
   before family counting.
3. For every remaining opaque pixel, compute hue, saturation,
   value; assign family (centre-offset phase, §1) or neutral
   per §1.
4. Report, per role and per family: distinct tones, the tone
   list, and pass/fail against the class ceiling (§2).
5. Report the bookkeeping rows separately: declared skin
   tones present (the skin count — §1, never a wedge number),
   declared accent tones present, neutral tones.
6. Report the semi-transparent count separately, always — a
   zero is a finding, not an omission.

Worked example (the programme's construction proof): a 32x48
refinery worker — skin 2 tones, hair 3, dress ramp 3 in its hue
family, accent 1, neutrals 2 — passes the Vesper ceiling of 3.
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
   estate-local nearest-tone mapper whose algorithm is named in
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
  write (the estate's artefact-verification rule): write, reload,
  count the reloaded bytes.
- Sentinel pair before a gating run: one fixture sprite at
  budget (must pass) and one planted over-budget sprite — a
  single-hue gradient block one tone over the ceiling of the
  class being gated (5 tones against overworld, 9 against
  hero, 4 against workers; must fail, naming the family).
  If the planted failure passes, the run is void.
- A palette pass is a numeric floor. It says the set is inside
  its discipline; it never says the set is good. Keeper quality
  is the Owner's eye (`game-2d-prepare-keeper-gates`).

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
of record is the fathom art/media skill; this skill owns the
budget semantics, not the tools. The Aseprite pipeline's
`ramp_walk@1` (see `dev-lua-aseprite-apply-tiger-style`) is the
in-.aseprite annex for stepping pixels along a declared ramp —
it is not a second budget route: the budget verdict always comes
from §3's count, whichever mapper moved the pixels.

- **shameless (NTRanch):** Vesper ceilings — at most 3 tones per
  hue family, skin 2, accent 1.
- **phlow visualizer + lumen (Qompass):** the class bands of
  §2 — hero class at most 8 tones per hue family, overworld
  class at most 4. (The former "SoulQuest discipline, 4-6
  tones" line was struck 2026-12-20 with the §2 table.)
The counting code does not change between orgs; the declared
budget in each set's spec does.

## Guardrails

- Preconditions: the frozen spec declaring the set's budgets (tones per hue family by class band) exists, and the counting definitions (hue family, neutrals, alpha rule) are fixed before any sprite is counted.
- Forbidden: merging near-identical tones under an unnamed tolerance to make a count pass; deriving the target palette from the offending sprite's own clusters; counting a whole sheet to hide one over-budget role; curing by any route other than the deterministic remap with its output hash re-verified.
- Stop conditions: a sprite counts over budget — it is refused by name and does not go downstream; a semi-transparent interior (alpha bleed) refuses the sprite as flat art whatever its counts say.
- Owner-escalation acts: none by default; changing a declared ceiling is a spec act by the spec's owner, not an enforcement-side adjustment.

## Outputs

- Artefacts: the per-sprite tone count by hue family against the declared ceilings, the over-budget refusals by name, and — where remap is the cure — the remapped sprite with its re-verified output hash.
- Homes: the count and refusal record lands in the job's record beside the set's frozen spec; remapped frames return to the set's home for assembly.
- Formats: counts per role and per hue family (never sheet-averaged); any tolerance used is named in the record with its value, or the count is exact.
- Verification: the count is taken from the actual pixels under the fixed definitions, and a remap's output hash is re-verified after the remap, not trusted from the tool's return.
- Failure output: the over-budget sprite named with its counts and the ceiling it broke — never a set passed on an averaged or laundered count.

