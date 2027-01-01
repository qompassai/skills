---
name: diver-acp-maintain
description: ACP in Diver — Agent Context Protocol structure. Use when resuming or extending a project that carries an agent/ context tree in diver, when working on diver's lua/ai/acp/ implementation, or when the Agent Context Protocol (prmichaelsen) must be kept distinct from the Agent Client Protocol.
compatibility: >
  Requires Diver (the Owner's Neovim config) on primo with its lua/ai/ modules and a project carrying an agent/ context tree; the structure of record is prmichaelsen/agent-context-protocol v7.2.1. Diver implements the project-local slice only — the protocol's global ~/.acp/ tree is not implemented in diver and no such tree exists on primo or hatch.
metadata:
  domain: neovim
  language: lua
---

# ACP in Diver — Agent Context Protocol structure

Codified 2026-11-30 (tutorial-adaptation pass D) from the
prmichaelsen/agent-context-protocol study (v7.2.1, 2026-09-22/23)
and diver's delivered implementation. Before this skill, the
knowledge lived only in diver's code; a future agent re-derived
it from the repo. Source  for the study:
`records/` §1.13 / §4 G4.

## The two protocols — never conflate them

- **Agent Context Protocol (ACP, prmichaelsen)** — a
  documentation/planning harness: how an agent's project context
  is laid out on disk so any session can resume from files.
- **Agent Client Protocol (ACP, the editor protocol)** — the
  wire protocol between editors and agents. Same acronym,
  different thing. Diver implements both, in separate modules,
  on purpose: the context module is named `context.lua`, not
  `acp.lua`, precisely so the two are never confused (diver
  `lua/ai/README.md`).

## Agent Context Protocol structure (what diver carries)

- `@acp.*` dot-notation commands (e.g. `@acp.init`) discover and
  operate on the context tree from anywhere.
- Layout: an `agent/` directory holding `design`, `specs`,
  `milestones`, `tasks`, `patterns`, plus `agent/index`.
- **`progress.yaml` is authoritative** for project state — when
  prose and progress.yaml disagree, progress.yaml wins.
- Global tree (protocol spec, not implemented in diver): the
  prmichaelsen layout puts a global tree at `~/.acp/` holding
  `AGENT.md` and a merged `agent/` (commands merged across
  projects), with per-project trees overriding. Diver carries
  the project-local slice only — no `~/.acp/` tree exists on
  primo or hatch and no diver code resolves one, so never
  treat the global tree as available state.
- Status surfaces render from the tree (e.g. `acp.status.md`).

## Diver implementation map (the workstation `~/Diver`)

`lua/ai/acp/`: `init.lua`, `protocol.lua`, `rpc.lua`,
`session.lua`, `store.lua`, `registry.lua`, `permissions.lua`,
`health.lua`, `commands.lua`, `ui.lua`. The Agent Client
Protocol side lives under `lua/ai/a2a/` (client side) and the
context-protocol naming separation above. Regenerated
2026-09-23 to leverage both protocols, Tiger Style, nvim 0.13+.

## Working rules

- When resuming a project that carries an `agent/` tree, read
  `progress.yaml` first; treat it as the state .
- New ACP-facing work goes in the matching `agent/` bucket
  (design/specs/milestones/tasks/patterns), not in ad-hoc files.
- Never rename or merge the two protocol modules to "simplify"
  the acronym collision — the separation is the design.
