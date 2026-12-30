# Touch map — docs-context7-fetch-library-docs

Fetch current library documentation through the ctx7 CLI against the
Context7 hosted index, under project cures (no @latest installs, no
ctx7 setup, user-held credentials, public-only queries). The skill
is a procedure over an external tool: it reads nothing in the project
tree and writes nothing; its touches are the binary it invokes, the
hosted service it queries, and the credential it may be handed.

## touches

- files_read:
  - none inherent — the procedure takes the user's question and the
    project's stated library/version as conversational input
- files_written:
  - none — command output is returned to the conversation; the skill
    never writes configs, profiles, or skill files (that is what
    `ctx7 setup` would do, and setup is barred)
- binaries:
  - `ctx7` (npm package `ctx7`, third-party, Upstash) — invoked only
    as already installed at a pinned version recorded by the
    installing act; this skill never installs, updates, or removes
    it, and never invokes it via a floating tag (`@latest`)
  - `npm` / `npx` — named only as the barred install route; not part
    of the procedure
- external_services:
  - the Context7 hosted documentation service (context7.com) —
    every `library` / `docs` / `search` query is transmitted to it;
    queries are public-library questions only (SKILL.md cure 4)
- credentials:
  - `CONTEXT7_API_KEY` — optional; custody is primo `pass`, injected
    as an environment variable at invocation time only; never
    written to a file by this skill
  - the OAuth token stored by an user-performed `ctx7 login` —
    custody is the tool's own store on the machine where the user
    logged in; the skill reads status only via `ctx7 whoami`
- paths:
  - none of its own; the barred setup face would have written agent
    config files and skills directories (`.mcp.json`,
    `.cursor/mcp.json`, `.opencode.json`, per-agent skills dirs) —
    recorded in `references/commands.md` as the reason for the bar

## portability

- class: B (bound) — the procedure is bound to a third-party hosted
  service and a third-party binary; there is no offline or self-hosted
  form of the upstream tool. Named portability path (per the D3 rule
  that boundness without a named path is a defect): the project's
  clean-room build of the context7 CLI/MCP surface in the
  musashi / edging programme (hatch
  `~/workspace/musashi-tui-programme-20261220/`), commissioned
  2026-12-20; until it lands, the fallback is the project's existing
  web search/fetch against libraries' own published documentation.
