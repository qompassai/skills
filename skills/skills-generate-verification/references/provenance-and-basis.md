# Provenance and basis — generate-verification

What the SKILL.md itself states as its basis and provenance, recorded
exactly; no procedure is added here.

## Source

Rewritten 2026-12-17 for the project from `cursor/plugins`
(https://github.com/cursor/plugins), `pstack/skills/create-verification-skill`
and its feature-map example, read at commit
`21fd23b108e61ccfbc99f48a07a3168dbec8e052`. MIT License, Copyright
(c) 2026 Lauren Tan.

Pass record: `records/`,
for the the authoring machine record records/

## Project changes (as stated in the SKILL.md)

The fences in the SKILL.md, the project drive routes, the deliberate
doctor failure in section 4, and the project skill home.

## Drive routes and named project skills the procedure rests on

- Existing harnesses first. Otherwise: Playwright for web, tmux or a
  PTY for CLI and TUI, plain HTTP for a service.
- A stdio client for an MCP server:
  `ai-mcp-mcp-skill-async-validate-server-contract`.
- A desktop GUI: `an external guide`.
- Long or heavy launches run as detached units under
  `job-guards-apply`.
- SFW and NSFW evidence homes are labelled per
  `ai-mcp-mcp-skill-over-mcp-async-operate-`.
- Upkeep of a generated skill is `skills-maintain-verification`;
  proving code properties is `skills-generate-formal-verification`
  (named in the frontmatter description as this skill's boundary).

## Validation state (as stated in the SKILL.md)

- `bespoke skill-verify` and `bespoke adapt-verify` results are in the
  pass record named above.
- Not done: no agent has been observed with and without this skill, and
  no verification skill has been generated with it yet. It is unrated
  under `skill-trust-record`.
