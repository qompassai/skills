---
name: media-art-direction-run-loop
description: >-
  Iteratively art-direct AI-generated artwork to a keeper: establish style-authority references, chain focused edits from the last accepted version (primo-local Qwen edit route by default; media.generate_image snapshot resumption when the hosted route is used), keep a recorded keeper chain (path + snapshot ID + SHA-256), and present every version phone-readable with its provenance. Trigger when the user asks to create, refine, or iterate on title art, key art, or any generated image, including a portrait or restyle "in the style of" a named work, game, or artist.
metadata:
  domain: art-and-media
compatibility: Requires primo for the routes of record — the local Qwen instruction-edit route (~/.local/share/primo-local-edit-route/edit-local.py, its weights verified present before a job is planned on it) and wai txt2img for origination; a hosted edit route is a recorded fallback only, never the default.
---

# Art-Direction Loop

Turn a vague "make me title art" into a converged keeper through tight,
recorded iteration. The loop exists because unguided regeneration drifts:
every edit must chain from the last accepted version, change one thing,
and be recorded — otherwise you redo rejected experiments forever.

Plain-English version: you agree on the style first, then make one small
change at a time, keep a written record of every version that worked, show
each one so it reads on a phone, and stop when the user says keeper.

## Route of record for edits (promoted 2026-12-03, G-1 cure)

Still **edit/conditioning** on an existing canvas runs on primo, not on a
hosted API: the local Qwen instruction-edit route
(`~/.local/share/primo-local-edit-route/edit-local.py`,
faithful config; record + D-1461 provenance:
`~/workspace/primo-local-edit-route-20261127/`). This is the self-
sufficiency doctrine applied (the user, 2026-12-03): a capability that
exists only behind a paid API does not count as had, and paid routes
are never load-bearing. The hosted `media.generate_image` edit route is
demoted to **optional accelerant / fallback** — usable when primo is
unreachable or for a deliberate comparison strike, never the default;
a lane that uses it says so in its record, with the reason. Origination
(txt2img) is unchanged: wai on primo (D-1525).

Chaining on the local route is by **file path + SHA-256**: the keeper
chain (§3) records the local output's path and hash, and the next edit
takes that file as its canvas. There are no snapshot IDs on this route;
the `snapshot_id` fields below apply only when the hosted route was
actually used. Licence fence: the local stack is Qwen Research License
— internal / non-commercial use only; nothing produced through it is
shipped or monetised.

Provisioning caveat (2026-12-22): the route was found unprovisioned on
primo that day — no Qwen-Image-Edit weights on the box, only edit
blueprints — so a named-work restyle fell back to the hosted tool with
real references passed and the reason recorded. Verify the weights are
present before planning a job on this route; until a reprovisioning is
recorded, treat the fallback as the expected path, not a surprise.

## 1. Establish style authority first

Before generating anything, collect the reference images that define the
look (user-supplied art, prior keepers, style refs). Record for each:

- File path
- `snapshot_id` (if it came from `media.generate_image`)
- SHA-256 hash (so a later session can verify it is the same bytes)

These references outrank your taste. When an edit drifts from them, the
references win.

### A named work's style is an artefact, not a description

"In the style of <named work>" makes that work's actual art the style
authority. A text paraphrase of the style ("<work> visual-novel style"
in a prompt) is not a reference: it is the model's guess at the words,
and it routinely invents a glossier grammar than the work has.

- **Find the work's real art first.** When the project has extracted,
  censused, or banked the named work, its artefacts are the authority:
  locate them through the work's closure/census record, pick reference
  images from the extracted art itself (a crop of a packed atlas is a
  reference; record the source artefact, the crop, and both hashes,
  verified against the tree's own sums where they exist), and pass
  those images to the generation route. Read the style descriptors
  off that art, not off the work's reputation.
- **Adapted capability must be used, not just possessed.** If RE or
  adaptation work on the named work produced skills, tools, or routes
  (extraction corpus, local img2video, a codified expression or pixel
  method), the job runs through them. Reaching for the general hosted
  tools because they are nearer is the failure this section exists to
  stop, even when the result looks plausible.
- **When the real art or the project route cannot be used** — no
  extraction exists, the local route is unprovisioned, a licence fence
  bars it — that is a named fallback, stated before or with the
  result, with the reason. The fallback still passes whatever real
  reference images exist; only the route changes. A result made from
  a text description alone is labelled exactly that, never presented
  as the named work's style achieved.
- **Provenance rides with the presentation (§4), unprompted.** Every
  presented version states what reference art went in, which route
  generated and animated it, and any fallback taken. The user should
  never have to ask whether the project's own work was used; if the
  honest answer would be "no", the job was routed wrong.

**Keeper-portrait governance (2026-12-01).** For character
work, this authority model sits under KEEPER-PORTRAIT
GOVERNANCE (the user, 2026-12-01): the keeper portrait is the
governing canon source for characteristics built into
specs of record. Pin measurements remain artefact
evidence; where a reference or pin conflicts with the
keeper portrait, the conflict is reported and the
portrait governs the canon entry. A user-supplied
reference that conflicts with a character's keeper
portrait does not outrank it. (Added 2026-12-01, U-MEDIA,
per A-MEDIA D-B2.)

### Descriptor axes for the authority record

Path + hash says *which* references govern; it doesn't say *what
look* they define. When recording style authority, also record
descriptors on five axes, using the vocabulary mined from the
doujin corpus's per-work STYLE.md records (60 works, census
2026-11-29: `~/workspace/doujin-style-consumer-20261129/REPORT.md`;
works cited by slug under
`~/workspace/hypnosis-doujin-corpus-20261027/corpus/`). A named
descriptor can be targeted or avoided in an edit prompt; an
unnamed one drifts.

- **Line** — *clean line* (the corpus default) / *pencil-soft
  line* (pencil-tool main lines aiming for a soft impression;
  thin evidence, one fully-described work) / *heavy-black pen*
  (finely shadowed pen, heavy black shading; 5/60).
- **Shading** — *screentone-regional* (tone in regions, skin
  flat; 29/60 monochrome works) / *flat colour + soft shading*
  (10/60) / *cel + airbrushed blush* (4/60) / *glossy highlight*
  (glossy skin/fluid highlights; 4/60). Blush/sweat/tear
  detailing is a near-universal accent in the corpus (22/60).
- **Palette** — *monochrome + cover-colour reservation* (colour
  spent only on covers; 11/60) / *full colour* (18/60) /
  *speaker colour channels* (colour assigned per speaker or
  state as an attribution device; 19/60 — full treatment in
  `media-manga-produce-pages`).
- **Composition** — *panelled grid* (31/60) / *splash-dominant*
  (large central splash + small satellites + bottom strip;
  13/60) / *full-bleed single* (28/60) / *composite collage*
  (panel-less sub-scene collage; a CG-set form, and a named
  avoid for composed pages).
- **Atmosphere** — the corpus under-records this axis (1/60
  describe mood directly); attested terms are *sparkle/glow*
  (pink sparkle grounds, glow effects; 3/60) and *constant
  minimal background* (one minimally detailed setting held
  unchanged across a set; 4/60). Treat atmosphere descriptors
  as provisional until a reference set supplies its own.

## 2. Iterate with snapshot chaining

- Every edit chains from the last **accepted** version — never from a
  rejected one. On the local route of record (above) that means passing
  the accepted file as the next canvas; on the hosted route, when it is
  used, it means `resume_from_snapshot_id` pointing at the last accepted
  snapshot.
- **Exception — fresh-generation rounds (user-approved,
  Piper, 2026-11-01).** For a fresh round of new-character
  candidates, generate fresh per candidate with **no
  snapshot resumption** from prior-round images; the
  designs are carried by the written SHOULD text spec
  instead. Practice of record: the Piper fresh set,
  2026-11-01 (`~/memory/2026-11-01.md`) — a deliberate,
  user-approved refusal of resumption for fresh rounds.
  The chaining rule above governs edits *within* a round
  and keeper iteration; it does not forbid a fresh round.
  (Exception added 2026-12-01, U-MEDIA, per A-MEDIA D-B1;
  supersedes the absolute form of the rule.)
- **One focused change per edit.** "Make the streams terminate at the
  frame corners" is one change; "…and also change the sky" is two — split
  them. Single-change edits are reviewable; multi-change edits are not.
- Name each generation (`name` param) for the change it makes, and save
  under `~/workspace/<topic>/`.

## 3. Keep the keeper chain

Every accepted version gets one line in your notes (and in the final
report):

```
<file path> | snapshot <id, or "local route" when none> | SHA-256 <hash> | what changed
```

The latest keeper is the only resume point. Rejected versions are kept on
disk but never resumed from.

## 4. Present phone-readable

The user reviews on his phone. Every version is shown inline (sandbox link)
with a one-line note of what changed — no walls of text between him and
the image. The same note carries the provenance line from §1: reference
art used, generating/animating route, and any fallback with its reason.
Verify the link or attachment path resolves to the exact verified file
before sending; a correct file behind a wrong path is a failed
presentation, and the user discovering it is the defect.

## 5. Convergence rules (learned the hard way)

- **Lock typography/logo before composition.** Typeface and logo treatment
  settle first; background and effects iterate around them.
- **Effects terminate at frame boundaries.** Beams, streams, and circuit
  traces plug into the logo's frame and stop there — nothing crosses into
  the title interior. The title area stays clean and dark so the lettering
  reads at a glance.
- **Character consistency is a contract.** Once the user approves a detail
  (a hairstyle, an outfit, a palette), every subsequent edit preserves it —
  rproject it in each prompt.
- **Density vs. readability is the eternal tradeoff.** When the user asks
  for more density, add it *around* the focal elements, never *through*
  them.
- **Report misses honestly.** If the edit did not do what was asked (e.g.
  traces still cross the letters), say so, show it, and run a corrective
  pass — never present a miss as a hit.

## 6. Rejected experiments

Note each rejection briefly — what was tried, why it was rejected — so a
later session does not re-propose it. Example: "fiber-orb moon replacement
— rejected, read as a sci-fi planet, not telecom"; "glass-prism moon —
rejected, spectrum beams washed across the title."

## 7. Never touch a repo

Artwork deliverables live in `~/workspace/<topic>/` only. Promoting art
into a game repo (or committing/pushing it) needs its own explicit
authorization — it is never part of this loop.

## 8. When the failure is consistency, not composition

Some title-art failures are not composition problems: the piece
keeps drifting from the established look or subject across
otherwise sound iterations. Work those on the escalation ladder
(full procedure: `game-character-produce-character-art` reference 08):

- **Corrective lines first.** A short list of corrections for
  what this artwork's route repeatedly gets wrong, recorded with
  the style authority (§1) and admitted only when a line has
  fixed an observed, recorded failure — never a style
  re-description; the references carry the style.
- **Closest authority as the edit base.** When several style
  authorities could condition the edit, chain from the one
  closest to the target (subject pose/framing → viewpoint →
  lighting register), not from the most recent file. On
  single-canvas edits the accepted keeper remains the base; the
  closest-authority rule governs which *reference set* rides
  along.
- **Split the stages** when the subject holds alone but the
  composed piece breaks it: subject first on its own canvas,
  then composition — deterministic composite before a generative
  composition pass.
- **Route by capability class**, per
  [references/local-route-rubric.md](references/local-route-rubric.md):
  local routes are the routes of record; a hosted accelerant is
  a recorded exception, never the plan.

Character work proper (a cast, identity governance, face sets)
belongs to `game-character-produce-character-art`; this section is the
ladder's title/key-art application only.

## Activation

A dedicated activation tool wraps this skill at load time. The
`<skill_content>` envelope is applied by the harness — it is never baked
into this file. The envelope's resource manifest is filled by the
harness at load time:

<skill_resources>
</skill_resources>

- **Dedup:** the harness tracks activated skills per session. If this skill
  is already in context, skip re-injection — never load it twice.
- **Subagent delegation:** not recommended. The loop is a tight
  user-feedback cycle; each iteration needs the user's eyes. Keep it in the
  main session.
## Available connectors

Use `muse.connector_search` to find the current connector docs before following
recovered instructions.

## References

- `references/local-route-rubric.md` — which project route runs which job
  class, routing-rule form, and failure classes with their cheapest fix.
  Open with `muse.read` before routing a consistency failure or any job
  whose route class is in doubt.
- `references/touch-map.md` — binaries, paths read and written, sibling
  skills, and provisioning for this bundle. Open with `muse.read` before
  moving the loop to another machine or changing what it touches.
- `evals/evals.json` and `evals/files/` — the skill's eval cases (style
  authority, one focused change, fresh-round exception, repo boundary,
  consistency ladder, convergence rules, named-work style). Open with
  `muse.read` when running or extending the evals.
- `flake.nix` and `flake.lock` — the provisioned environment generated
  from the touch map. Open only when regenerating provisioning; cure
  the touch map, not the flake package list.

## Guardrails

- Preconditions: the style authority is established first (§1) and the route class is settled (local routes are the routes of record; the local edit route's weights are verified present before a job is planned on it).
- Forbidden: touching a repo with artwork — deliverables live in ~/workspace/<topic>/ only, and promotion into a game repo needs its own explicit authorization; presenting a miss as a hit; re-proposing a rejected experiment without noting its rejection.
- Stop conditions: the edit did not do what was asked — say so, show it, and run a corrective pass rather than iterating silently; the failure is consistency, not composition — climb the §8 ladder instead of re-rolling composition.
- user-escalation: each iteration needs the user's eyes; the loop stays in the main session and never delegates the feedback cycle away.

## Outputs

- Artefacts: the iterated artwork itself, one focused change per round, presented phone-readable; the keeper chain — each accepted keeper's file path and SHA-256 recorded, with the next edit chained from the accepted keeper (or the closest authority, per §8).
- Homes: ~/workspace/<topic>/ only; artwork is never promoted into a repo under this skill.
- Formats: the settled typography and logo treatment locked before composition iterates; effects terminate at frame boundaries and the title area stays clean and dark.
- Verification: every approved detail (hairstyle, outfit, palette) is rprojectd in each subsequent prompt and checked in the result; misses are reported honestly with a corrective pass, and rejected experiments are noted with their reason.
- Failure output: the named miss — what was asked, what the edit actually did, and the corrective pass run — never a miss presented as a hit.
