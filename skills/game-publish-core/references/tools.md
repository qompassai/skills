# References — tools, paths, companion skills

Verified against live project artefacts at authoring (2026-12-31).

## Companion skills

- `game-publish-google-play` — Google Play channel skill (this family).
- `game-publish-fdroid` — F-Droid channel skill (this family).
- `game-publish-website` — direct distribution via qompass.ai (this family).
- `release-fdroid-publish` — generic F-Droid mechanics the family builds on.
- `ai-mcp-mcp-skill-over-mcp-async-operate-broadside` — qompass.ai build,
  verify, deploy route (used by the website channel).

## Paths and routes

- Authoring corpus of record (this org's skills): hatch
  `~/workspace/custom-skills/`.
- Enrolment: gunsmith `skill-ingest` (gated build on primo), read-back in
  primo `~/.local/share/gunsmith/skill-records.json`.
- Gates: skillscan (primo `~/.local/bin/skillscan`), skillcompat (primo
  `~/.local/bin/skillcompat`).
- Release work on project games happens on primo via hatch
  `~/workspace/bin/primo-ssh`; mirrors at primo `~/.GH/Qompass/<repo>`.

## Venue documentation (source list)

Each channel skill carries its own venue source list, fetched from the
venue's own documentation at authoring and to be re-fetched at each
release (policy moves).
