# Qompass AI — Agent Skills

A collection of [Agent Skills](https://agentskills.io) from Qompass AI: the
working disciplines behind our engineering, game development, and research
tooling, published in the open so any compatible agent can use them.

Each skill lives in `skills/<skill-name>/` with a `SKILL.md` at its root —
frontmatter (`name`, `description`) followed by the procedure itself — plus a
`references/` directory where the skill carries supporting material. The
collection follows the Agent Skills format, so the skills can be browsed and
installed through [skills.sh](https://skills.sh) or copied directly into an
agent's skills directory.

## What's here

- **MCP engineering** — authoring, operating, and contract-testing Model
  Context Protocol servers, including the Tiger Style standard we write and
  review servers against: bounded tool surfaces, complete schemas,
  annotations from birth, and explicit error, timeout, and security
  contracts.
- **Language and framework standards** — per-language Tiger Style guides and
  framework work-on skills (Rust first, plus Lua, Python, TypeScript, C++,
  CUDA, GLSL, and more), each with the exact versions, contracts, and traps
  of its stack.
- **Game development** — the lumen engine and meister game-maker tooling,
  sprite and pixel-art production, animation discipline, Godot work, and the
  fathom reverse-engineering census/extraction families we use to study
  shipped games.
- **Media and documents** — audio, video, image, and document production
  workflows with verification gates.
- **Security and research** — red-team workflows, source-first audits, and
  research tooling.
- **Everyday assistance** — planning, scheduling, travel, food, home, and
  knowledge-work skills.

## Using a skill

Copy the skill's directory into your agent's skills folder (for example
`~/.claude/skills/`), or install it through your agent's skill tooling. The
`description` in each `SKILL.md` states when the skill applies; the body is
the procedure.

Some skills document Qompass AI's own tools (fathom, lumen, meister, phlow,
and others). Those tools are published in their own repositories under this
organisation; the skills describe their installed surfaces and contracts.

## Use as a plugin

The repository is also a plugin marketplace. Agents with a plugin system
can add it once and install the whole collection as a single plugin:

- **Claude Code** — `claude plugin marketplace add qompassai/skills`, then
  `claude plugin install qompass-skills@qompassai`
- **Codex and ChatGPT** — `codex plugin marketplace add qompassai/skills`
  (repo marketplace at `.agents/plugins/marketplace.json`)
- **Cursor** — add the repository as a plugin marketplace
  (`.cursor-plugin/marketplace.json`)
- **GitHub Copilot CLI** — `copilot plugin marketplace add qompassai/skills`
- **Gemini CLI** — `gemini extensions install https://github.com/qompassai/skills`

Agents without a plugin system — Windsurf, OpenCode, Cline, Goose, and the
other agents listed on [skills.sh](https://skills.sh) — read the same
`skills/` directory directly: install with `npx skills add qompassai/skills`
or copy any skill folder into the agent's skills directory.

## Licence

Apache License 2.0 — see [LICENSE](LICENSE). A few skills carry their own
`LICENSE` file inside their directory, inherited from the upstream work they
were adapted from; that file governs the skill it sits in.
