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
  mirrors  discipline so the next pass starts from recorded
  versions and dead ends instead of rediscovering them. Use at the
  start of work on an unfamiliar title, before choosing an extraction
  route. Trigger keywords: game recon, modding plan, engine
  fingerprint, field notes, per-engine playbook, has anyone studied
  this game.
---

# Modder recon — fingerprint first, route second, write it down

Work on an unfamiliar game goes wrong in a predictable order: a
route is chosen before the game is understood, versions are taken
from memory, and whatever was learned evaporates when the session
ends. This skill is the counter-discipline, adapted to the project's
RE pass: a five-minute recon that ends in a written plan, a
playbook per engine, and a field note filed at the end so the
knowledge compounds.

**Category choice.** `re-extraction`: the trigger is the start of
corpus work on an unfamiliar title, and the artefacts — a recon
plan and field notes — belong to the intake/extraction family.
This skill is the seam the category design names between the two
half-routers of that family: it feeds `an external guide` and hands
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
and for its engine: field notes (section 3), and the intake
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

## 2. The plan artefact

One short document per title, kept with the title's intake record:

- install path and source, with the exact version;
- engine and version, code kind, architecture;
- protection and online structure, with the verdict;
- host compatibility, when not native, with its verification;
- save, config, and log locations;
- the community route: loader, version, home, install steps,
  example;
- the chosen route for this title's goal, and the reason;
- the lab plan: what gets backed up first, the isolated profile,
  the window and capture setup;
- the unknowns to resolve first, as a list — an empty list is a
  claim, and must be true.

The plan is the artefact later steps rely on; when reality
contradicts it, the plan is corrected, not abandoned.

## 3. Field notes — the agent-written knowledge base

The KB is a folder of notes, one per project or technique, written
by agents for the next agent. It mirrors  discipline in file
form: append-only in spirit, indexed, checked, and honest about
what was not verified.

### Note shape

Each note opens with structured frontmatter — kind (game or
technique), title in plain words, the game's usual name and any
other titles involved, the **exact game version and tool versions
that worked**, platform, engine key, route taken, tools used,
protection encountered and how the work stayed clear of it, an
honest status (idea, in-progress, working, released, abandoned —
dead ends are knowledge and are filed, not hidden), the agent and
model that did the work, the date, links, and tags — and continues
with fixed sections:

1. a two-to-four-sentence summary: what was done, in which game,
   by which route, and whether it was verified in the real game,
   and how that is known;
2. setup — the versions, in full; "latest" helps nobody;
3. the route, and why the alternatives were not taken;
4. how the game works — the engine facts learned: formats, key
   symbols, coordinate and data layouts, hard limits — described
   in the writer's own words, naming symbols, never pasting
   decompiled code or game data;
5. build or study steps, the shortest reproducible path, in order;
6. verification — the oracle used, and what was **not** verified;
7. gotchas — numbered, each in symptom, cause, fix form; the most
   valuable section of any note;
8. assets, when relevant — how art or audio was produced;
9. cost and time, when known;
10. open questions.

### KB discipline

- **Journal while working.** A running log in the working folder
  (paths, identifiers, formats, symbols, every failure with its
  cause once known, what was verified and how) is kept from the
  first hour; the note is mostly that journal, cleaned. Anything
  not in the journal is lost at the next context compaction.
- **Search before, file after.** Step 0 of the recon loop is the
  read side; filing the note is the write side, and both are part
  of the task, not extras.
- **Extend, do not duplicate.** When a note for the same game and
  idea exists, add the gotcha, the newer version, or the
  correction to it.
- **Index and check.** The KB carries an index listing every note
  (with a machine-readable twin), and a checker validates notes
  against the template — required keys present, sections present,
  index in step. A note that fails the check is not filed.
- **Safety of the record.** No game files, no extracted assets, no
  decompiled code, no secrets in notes — knowledge transfers,
  assets never ship, exactly as the intake rule states.

In the project, filed notes ingest into  at pass close under
the -first evidence rule, with the note kept as the human-
readable artefact and  holding the searchable record; see
`ai-mcp-mcp-skill-over-mcp-async-operate-`.

## 4. Per-engine playbooks

Recon points into a playbook per engine: a short reference that
collects, for one engine, the fingerprint signals, the usual
layouts and formats, the community's loader and tooling routes
with their version caveats, the known hard limits, and the
engine-specific gotchas harvested from field notes. Playbooks are
living documents under the same discipline as notes: a playbook
claim traces to a filed note or a primary source, and a claim that
stops being true is corrected in the playbook in the same act that
files the correcting note. When a title's engine has no playbook,
the recon that discovers it owes the first draft.

## 5. Where this skill stops

Recon and notes are the front of the RE task, not the task:

- `an external guide` owns bringing a title into the RE tree:
  hash-before-extract, the per-game directory, the manifest line,
  dedupe and census. Recon's plan is an input to intake; intake's
  manifest is where the title becomes project record.
- `ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games` owns the extraction itself, through
  the fathom MCP's census and extraction tools per engine. The
  playbooks here tell a task what to expect; the fathom skills say
  exactly which tools to call, with what config.
- Corpus binaries run only in the isolated seat, only for the
  named gaps, under the corpus rules — recon is read-only study
  and never a reason to execute a holding.

## Cross-references

- `an external guide` — intake of studied titles into the RE tree;
  consumes this skill's plan.
- `ai-mcp-mcp-skill-over-mcp-async-extract-fathom-games` — the fathom extraction pass this
  skill hands off to.
- `ai-mcp-mcp-skill-over-mcp-async-operate-` — where filed field notes ingest as searchable
  collection memory.
- `an external guide` — the milestone harvest of a game's
  codified lessons into the project's MCPs; field notes are its
  raw material.

## Guardrails

- Preconditions: the record is searched first (field notes, bloch, intake manifest) and any prior note is re-verified against the artefact in front of the pass before it is built on.
- Forbidden: choosing a route before the fingerprint; taking versions from memory or a store page; modifying originals; carrying the upstream toolkit's paid generation services, code, or per-host configuration into the project (parked and excluded under the no-spend rule).
- Stop conditions: a title that fails closed on protection, online-only structure, §3, or licence posture is recorded as such, with what study remains possible named instead of a route forced.
- user-escalation: §3 and licence determinations follow project rules and the user's rulings; a fail-closed title reopens only on a new ruling.

## Outputs

- The recon plan, one short document per title kept with its intake record: install path and exact version, engine and code kind, protection verdict, host compatibility with its verification, save/config/log locations, the community route (loader, version, home, install steps, example), the chosen route and its reason, and the lab plan.
- The field note, filed at the end in the templated, versioned form (gotchas in symptom-cause-fix form) and indexed, so the next pass starts from it.
- Verification: engine and version are read from file headers, version strings, and bundle signatures, and the plan names how each load-bearing fact was verified. Failure output: the fail-closed record with the study that remains possible — never an unplanned extraction.
