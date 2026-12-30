# Touch map — find-skills

Discovers installable skills in the open agent skills ecosystem: check the skills.sh leaderboard, search with the Skills CLI, verify quality (install count, source reputation), and present options. Project intake ruling: in this project the skill is scoped to discovery only — any install routes through the project intake/provenance process, never the upstream `npx skills add -g -y` route.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - npx — Node's package runner — runs the Skills CLI: `npx skills find [query]`, `npx skills add <package>`, `npx skills update` (add/update are upstream commands; see the project discovery-only ruling in the intro)
paths_read:
  - none locally — discovery reads the remote skills.sh leaderboard and search results
paths_written:
  - none under the project discovery-only ruling — an install the user approves is written by the project intake process into the project skill tree ($HOME/workspace/custom-skills/ on hatch), not by the CLI's global install
processes_services:
  - none — no daemon or service
sibling_skills:
  - fleet-skill-finder-search (SK-0269) — the project's internal skill-finder route; the intake notes record the two as complements (internal vs external ecosystem discovery)
external_services:
  - skills.sh (https://skills.sh/) — the open skills ecosystem's leaderboard and listings; no account or credential named
  - GitHub (github.com) — skill packages are sourced from GitHub repos (e.g. vercel-labs/skills, anthropics/skills) and quality-checked against repo reputation

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill-card.md, references/project-intake-notes.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-04)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: npx
      provisioned_by: flake
      flake_attrs: nodejs
