---
name: game-lang-localize-shipped-title
description: >
  Localize a shipped game (Japanese → English is the proven case)
  end to end: carrier census of where the text lives, volume and
  font verdicts, route choice between runtime (A), static (B) and
  hybrid (C), glossary lock before drafting, draft translation via
  local engines with a human review gate, XUnity pack assembly,
  texture override instead of asset reinjection, and census-driven
  QA. Drives ardor's group-21 loc_* tools and MCP Tasks jobs. Use
  when a fathom extraction-close cue lands as a loc_intake_cue work
  item, when a title is named for translation, or when assessing
  what "fully English" would cost for a build. Trigger keywords:
  game localization, translate this game, full English, carrier
  census, loc_census, loc_pack_xunity, XUnity pack, glossary lock,
  route A B C localization.
metadata:
  evidence:
    strength: reviewer
    supporting-families: 2
    maturity: provisional
  origin_lane: ntranch
  content_label: nsfw
---


# Game Localization — assessment, route, execution, QA

The playbook for turning a shipped foreign-language build into a
playable English one without surgery on the game's asset files.
Tool surface: ardor group 21 (`loc_*`), designed in
`~/workspace/localization-tooling-20261211/RECORD.md` (§1.2 tools,
§1.3 human gates, §1.4 local-engine fence, §2 MCP Tasks, §2.4
fathom cue intake). Worked evidence of record: the Papakatsu
Pandemics (RJ01691692) assessment,
`~/workspace/papakatsu-english-20261211/REPORT.md` — every number
below marked "proven" comes from that pass. Image-carried text is
its own skill: **game-lang-translate-image-text**.

## 0. Triggers and the workspace

Two entry points, one workspace:

- **A fathom cue lands.** When a fathom extraction closes
  (placement + manifest line), the cue lane registers it via
  `loc_intake_cue` (payload: `programme`, `line`, `slug`,
  `placed_path`, `census`, `engine`, `s3_status`). The cue creates
  a **census-pending work item** — keyed by (`programme`, `line`),
  idempotent on replay — and nothing else. It NEVER auto-starts a
  census, a translation job, or a pack. Pick the item up
  deliberately; the cue is a queue entry, not a trigger.
- **A title is named.** Open the workspace yourself with
  `loc_open` over the build root; it fingerprints the engine
  (Unity Mono / Unity IL2CPP / other) from build evidence.

Either way: `loc_open` first. All later state — census, inventory,
glossary, translation store, image ledger, artifact ledger, job
store — hangs off the workspace id.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/game-lang-localize-shipped-title/SKILL.md (~3766 est. tokens)
