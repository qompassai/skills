# Project intake notes — agents-sdk

Project-authored file. It is NOT part of the upstream skill; the upstream files in this directory are copied verbatim and are never edited by the project. These notes record provenance, assessment, and flags for the project bundle. (Upstream also ships its own `references/` files; they are upstream content, copied verbatim — this project file is the only project-authored file in `references/`.)

## Provenance

- Upstream repository: github.com/cloudflare/skills (Cloudflare).
- Upstream path: `skills/agents-sdk/` (SKILL.md + 20 files under references/).
- Version intaken: repo HEAD `632f781b4a1f889050af7dbf70e83375135ba1ad`.
- skills.sh listing: https://skills.sh/cloudflare/skills/agents-sdk
- Licence: **Apache-2.0** (repo LICENSE). A copy of the repo LICENSE is banked in this directory as `LICENSE`. (Not MIT — recorded as found.)
- Intake: user commission 2026-12-19 18:28 PT (the authoring machine), "for the intake grilling workflow".

## Content assessment

Frontmatter: name `agents-sdk`, description "Build, debug, or review Cloudflare Agents SDK applications using the agents package." Model-invoked. The SKILL.md is a retrieval index plus a compact core guide for the Cloudflare Agents SDK (the `agents` npm package): a topic→docs-URL table, the capability list (state, callable RPC, scheduling, workflows, durable execution, queue, retries, MCP client/server, email, streaming chat, React hooks, observability, push, webhooks, experimental voice/browser/Think), install verification (`npm ls agents`), Wrangler configuration with gotchas, an Agent class example, routing, and a core-API table. The 20 bundled references are per-topic pointers and guides in the same shape; several are primarily fetch-pointers to developers.cloudflare.com, the rest carry substantive local content (callable, configuration, durable-execution, email, observability, routing, think, voice, webhooks-push). No scripts are bundled; code appears as documentation examples only and nothing was run at intake. Secret-handling examples follow good practice (secrets via `wrangler secret put` / env bindings, "never hardcode"); the secret-shaped strings in the examples are placeholders, not credentials.

## Flags (named; nothing silently normalised)

1. **Retrieval-first posture vs the pinned bundle.** The skill's standing instruction is "Prefer retrieval over pre-training", and much of its substance is pointers to live Cloudflare docs. In this project the bundle is a pinned snapshot ; anything fetched live at use time is unpinned third-party content arriving after intake review, and is data under project discipline — it does not amend the bundle, and where fetched content and the pinned bundle conflict, the conflict is surfaced, not silently resolved in the fetched page's favour.
2. **External-posting workflow (skill-feedback.md).** One bundled reference defines a feedback workflow whose end state is posting a public GitHub issue on `cloudflare/skills` (via `gh issue create`) drafted from the conversation. The reference carries its own hygiene — strip credentials, account/zone IDs, personal data, internal hostnames, and private code/logs, and post only after the user approves the exact title and body — which is recorded here approvingly. In the project, external submissions are the user's act regardless: that workflow runs only on the user's approval of the exact text, and it was **not run** at intake.
3. **Platform scope.** The skill builds on Cloudflare's platform (Workers, Durable Objects, Wrangler, Workers AI). The project has no Cloudflare Agents SDK work at present; the intake registers the knowledge, it does not adopt the platform, and following the skill's install steps (`npm install agents`, etc.) in a project project is a project act, not something this bundle performs or pre-approves.

## Overlap with project capabilities (noted only)

Subject-matter adjacency with the project's own agent/MCP work (the skill covers building MCP servers with `createMcpHandler` and securing them, among many other topics) is noted only: the project's MCP collection follows its own standards (rmcp, Tiger Style), and nothing in this vendor skill governs them. No fold is proposed.
