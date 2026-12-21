# Project intake notes — find-skills (project-authored file)

This file is the project's own intake record. It is NOT upstream content;
SKILL.md in this skill directory is an unmodified copy of the upstream
artefact named below.

## Provenance

- Upstream repo: github.com/vercel-labs/skills
- Upstream path: `skills/find-skills/` (single file: SKILL.md)
- Upstream commit: 97dc068369c333513f644050f39315cb745d73d4
- skills.sh URL: https://skills.sh/vercel-labs/skills/find-skills
- Licence: MIT (Copyright (c) 2026 Vercel, Inc., per the repo LICENSE copied
  into this skill directory as `LICENSE`)
- Upstream version: none stated in SKILL.md frontmatter

## Content assessment

A discovery workflow for the open agent skills ecosystem: understand the
need, check the skills.sh leaderboard first, search with the Skills CLI
(`npx skills find`), verify quality before recommending (install count,
source reputation, GitHub stars), present options with install information,
and offer to install.

## Flags recorded at intake

- Step 6 global install route: Step 6 instructs installing third-party
  skills with `npx skills add <package> -g -y` — a global install with
  confirmation skipped. That conflicts with project intake discipline.
  Project ruling for this intaken skill: it is scoped to DISCOVERY ONLY in
  this project. Any install of a skill it finds routes through the project
  intake/provenance process (fetch, read, provenance record, bundle
  construction, evals, validation) — never the `-g -y` route.

## Overlap notes

This skill overlaps the project's internal discovery routes
(`muse.skill_search` and connector search). Those remain the project's
internal discovery route; this intaken skill is the EXTERNAL ecosystem
discovery route (skills.sh / the open agent skills ecosystem). The two are
complements — noted only; no fold in either direction.
