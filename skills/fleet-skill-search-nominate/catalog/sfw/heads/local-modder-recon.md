---
name: game-re-modder-recon
description: >-
  Reconnaissance before extraction: a short, written recon loop that
  fingerprints an unfamiliar game (install layout, engine and version,
  managed or native code, protection, loaders and community route,
  saves and config locations, host compatibility) and ends in a
  written plan naming the chosen route; a library of per-engine
  playbooks the recon points into; and an agent-written field-note
  knowledge base — templated notes with versioned frontmatter,
  gotchas in symptom-cause-fix form, an index, and a check — that
  mirrors bloch discipline so the next lane starts from recorded
  versions and dead ends instead of rediscovering them. Use at the
  start of work on an unfamiliar title, before choosing an extraction
  route. Trigger keywords: game recon, modding plan, engine
  fingerprint, field notes, per-engine playbook, has anyone studied
  this game.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 1
    maturity: provisional
  category: re-extraction
  content_label: sfw
---


# Modder recon — fingerprint first, route second, write it down

Work on an unfamiliar game goes wrong in a predictable order: a
route is chosen before the game is understood, versions are taken
from memory, and whatever was learned evaporates when the session
ends. This skill is the counter-discipline, adapted to the project's
RE lane: a five-minute recon that ends in a written plan, a
playbook per engine, and a field note filed at the end so the
knowledge compounds.

**Category choice.** `re-extraction`: the trigger is the start of
corpus work on an unfamiliar title, and the artefacts — a recon
plan and field notes — belong to the intake/extraction family.
This skill is the seam the category design names between the two
half-routers of that family: it feeds `game-re-intake` and hands
extraction itself to the fathom skills (section 5).

**Provenance.** Adapted clean-room from
rehan-remade/universal-modder
(github.com/rehan-remade/universal-modder, MIT, (c) 2026 Rehan and
universal-modder contributors; seat LICENSE verified 2026-12-16 in
the linkwalk2 tranche-4 build, the seat created by the tranche's
authorised clone). **Non-transfers:** the source toolkit's paid
asset-generation spine — hosted per-call generation services for
sprites, models, audio, and video — is **parked and excluded
entirely** under the project's no-spend rule; no paid route, API key,
or hosted generation service is carried or recommended here. The
upstream CLI, its hooks, its per-host agent configuration files,
and its code are not copied, run, or depended on; they were read as
data only. Modding in the project sense means clean-room study and
extraction for the corpus programme — originals are never modified,
and nothing extracted ships.

## 1. The recon loop

Recon is short and ends in writing. Five steps, in order:

### Step 0 — search the record first

Before touching the game, search the project's records for the title
and for its engine: field notes (section 3), bloch, and the intake
manifest. A prior note hands over the exact versions, the route
that worked, and the gotchas — starting anywhere else repeats dead
ends at full price. Treat what is found as strong hints, not
gospel: versions move, so re-verify against the artefact in front
of you before building on a note.

### Step 1 — fingerprint the install

Read-only. Establish: install location and store or source; the
executables and their architecture; engine and version, from file
headers, version strings, and bundle signatures rather than from
the store page; whether code is managed, interpreted, or native;
protection present in or around the folder (and the parts that live
elsewhere — launcher-level and kernel-level protection does not
sit in the game folder); loaders or frameworks already installed;
mod, save, config, and log locations. When several engines' signals
appear, rank them and record the also-ran: launchers and web
helpers imitate engines constantly. A title not in any store
library is fingerprinted from its folder directly.

### Step 2 — check host compatibility

When the title is not native to the machine that will study it,
record the pairing explicitly: host OS and CPU against the game's
build and graphics API, the compatibility layer and its version,
and how the pairing was verified (a probe, a log, a screenshot).
Search the record by situation and by exact error text before
debugging a pairing from scratch.

### Step 3 — research the living community

Versions move; never route from memory. In order: the game's own
wiki and modding pages; the mod hubs where its community actually
publishes (which also reveal which frameworks the popular work
depends on); source repositories for loaders, decompilers, and
SDKs; and recent announcements, because a loader may be days old.
Capture the loader's name, home, **current version**, the game
versions it supports, its install steps, a minimal working example,
and where its logs go.

### Step 4 — decide, and write the plan

Weigh protection, online-only structure, and the title's §3 and
licence posture under project rules; a title that fails closed is
recorded as such, with what study remains possible named instead.
Then pick the cheapest route that reaches the goal, in this order
of preference: an official loader or API route; data and asset
study; managed-code patching in the lab; native hooking in the
lab; reimplementation or decompilation. Write the plan before any
build work (section 2).


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-re-modder-recon/SKILL.md (~2773 est. tokens)
