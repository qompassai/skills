# Provenance and basis — generate-verification

What the SKILL.md itself states as its basis and provenance, recorded
exactly; no procedure is added here.

## Source

Rewritten 2026-12-17 for the estate from `cursor/plugins`
(https://github.com/cursor/plugins), `pstack/skills/create-verification-skill`
and its feature-map example, read at commit
`21fd23b108e61ccfbc99f48a07a3168dbec8e052`. MIT License, Copyright
(c) 2026 Lauren Tan.

Lane record: `~/.local/share/claude/skills-deep-pass-20261217/RECORD.md`,
for the hatch record pstack-review-20261217.

## Estate changes (as stated in the SKILL.md)

The fences in the SKILL.md, the estate drive routes, the deliberate
doctor failure in section 4, and the estate skill home.

## Drive routes and named estate skills the procedure rests on

- Existing harnesses first. Otherwise: Playwright for web, tmux or a
  PTY for CLI and TUI, plain HTTP for a service.
- A stdio client for an MCP server:
  `ai-mcp-mcp-skill-async-validate-server-contract`.
- A desktop GUI: `ai-mcp-mcp-skill-over-mcp-async-operate-seahawk`.
- Long or heavy launches run as detached units under
  `fleet-job-guards-apply`.
- SFW and NSFW evidence homes are labelled per
  `ai-mcp-mcp-skill-over-mcp-async-operate-bloch`.
- Upkeep of a generated skill is `fleet-skills-maintain-verification`;
  proving code properties is `fleet-skills-generate-formal-verification`
  (named in the frontmatter description as this skill's boundary).

## Validation state (as stated in the SKILL.md)

- `bespoke skill-verify` and `bespoke adapt-verify` results are in the
  lane record named above.
- Not done: no agent has been observed with and without this skill, and
  no verification skill has been generated with it yet. It is unrated
  under `fleet-skill-trust-record`.

## Version pin (Step 0, 2026-12-28)

Pinned by lane grill-s0-adapt: pstack **0.15.51** (plugin.json in the
checkout of record, hatch
`~/workspace/cursor-plugins-review-20261217/repo/pstack`), cursor/plugins
@ 572c11662fb2a377c3704d21a73bd0ab1034459f. This pair was verified
firsthand as the estate adaptation of the upstream verification pair
(provenance above: rewritten 2026-12-17 from the named upstream skills
at the pinned commit) and dispositioned ALREADY-ADAPTED in the Step-0
record; Step 0 added the citation pin, the check-4 Guardrails/Outputs
sections, `allowed-tools`/`compatibility` declarations, and fresh
skill-evals/1.1 receipts — not a duplicate adaptation.

Pin update (Step 0 cure, 2026-12-28, lane grill-s0-cure): the Step-0
citation pin above now reads pstack 0.15.51 at cursor/plugins
572c11662fb2a377c3704d21a73bd0ab1034459f. The 2026-12-17 rewrite
provenance at the head of this file still names the commit that
rewrite was actually read at (21fd23b108e61ccfbc99f48a07a3168dbec8e052)
— that is history, not the citation pin, and is left as written;
the Astra 6.3 review verified the route set byte-identical between
that baseline and the current pin.
