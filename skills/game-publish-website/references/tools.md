# References — tools, paths, companions

Verified against live project artefacts at authoring (2026-12-31).

- Site route: the project site (qompass.ai) is built, verified, and
  deployed via broadside — companion skill
  `ai-mcp-mcp-skill-over-mcp-async-operate-broadside`. Deploys are
  receipt-checked; a deploy without its verification step is not done.
- Artefact host: the game's own GitHub repo releases (org qompassai);
  the artefact attached there must be byte-identical to the one the
  download page serves (same SHA-256, checked mechanically).
- Archive verification: zip CRC/structure check on primo (via hatch
  `~/workspace/bin/primo-ssh`) against the packaged artefact.
- Companion skills: `game-publish-core` (field sheet, split, record
  shape), `game-publish-google-play`, `game-publish-fdroid`.
