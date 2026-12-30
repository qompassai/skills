# ctx7 command surface — documented basis

The documented basis for `docs-context7-fetch-library-docs`, rprojectd
in project wording from the upstream skill bundle: upstash/context7 @
`c06841ef69327d3007203e249266ce7597d96f79`, `skills/context7-cli/`
(SKILL.md 2,087 B, references/docs.md 7,201 B, references/setup.md
2,194 B; MIT). Upstream copies are held at hatch
`~/workspace/context7-intake-20261220/upstream/context7-cli/`. Nothing
in the upstream bundle is executable: it is three Markdown files. All
executable surface is the `ctx7` binary itself, which this skill
never installs (SKILL.md cure 1).

## Documentation commands (the covered face)

```bash
# Step 1 — resolve a library name to a Context7 ID (query required)
ctx7 library react "How to clean up useEffect with async operations"
ctx7 library nextjs "How to set up app router with a proxy" --json

# Step 2 — fetch docs for the resolved ID (leading slash required)
ctx7 docs /reactjs/react.dev "How to clean up useEffect with async operations"
ctx7 docs /vercel/next.js "How to set up app router" --tag 16.2.9
ctx7 docs /websites/twilio "How to send an SMS" --language Ruby
ctx7 docs /reactjs/react.dev "How to use hooks" --json

# One-step — search every library, no ID needed
ctx7 search "How to stream an OpenAI response from a Next.js route"
ctx7 search "How to send an SMS" --library Twilio --language Ruby
ctx7 search "How to cache a server function" --library Next.js --library-version 15.4.0
```

Result fields from `ctx7 library`: Library ID (`/org/project`), Name,
Description, Code Snippets (count of available examples), Source
Reputation (High / Medium / Low / Unknown — vendor-assigned), Benchmark
Score (vendor-assigned, 100 highest), Versions (indexed versions, if
any). Selection order of record: name match, description relevance,
snippet coverage, then the vendor fields as tie-breakers (SKILL.md
cure 5).

Call bounds (upstream discipline, kept): at most 3 `ctx7 library`
calls and at most 3 `ctx7 docs` calls per question; one topic per
`docs` query; `--tag` takes the version exactly as the user or the
project manifest states it, including ranges.

Output forms: prose + code snippets with titles and language tags,
and info snippets with breadcrumb context. `--json` yields structured
output; non-TTY output carries no spinners or colour.

## Authentication commands (user-held; SKILL.md cure 3)

```bash
ctx7 whoami              # read-only: current login status (name + email)
ctx7 login               # OAuth — opens a browser (user act)
ctx7 login --no-browser  # OAuth — prints the URL instead (user act)
ctx7 logout              # clears stored tokens (user direction only)
export CONTEXT7_API_KEY=…  # key injected from primo pass at invocation
```

Most documentation commands work without login; login raises rate
limits. Upstream notes one exception on the setup face: `ctx7 setup`
requires login unless `--api-key` or `--oauth` is passed — moot here,
since setup is barred (below).

## The setup face (described, barred — SKILL.md cure 2)

`ctx7 setup` is a one-time configurator with two modes:

- **MCP server mode** (`--mcp`, targets `--claude` / `--cursor` /
  `--opencode` / `--pi`): writes an MCP server entry into the agent's
  config file (`.mcp.json`, `.cursor/mcp.json`, `.opencode.json`), a
  Context7 rule file instructing the agent to use Context7 for
  library docs, and a `context7-mcp` skill into the agent's skills
  directory.
- **CLI + Skills mode** (`--cli`, per-agent install locations): writes
  a `find-docs` skill into the agent's skills directory plus the same
  rule file.

`--project` scopes the writes to the current project; `--yes` skips
confirmations; `--api-key` / `--oauth` select the auth route. Every
one of these writes lands in project-governed territory (harness
configs, skills directories) without passing project intake — which is
why the project bars the command rather than wrapping it. The two
vendor skills named here (`context7-mcp`, `find-docs`) are separate
skills.sh artefacts; either enters the project only through its own
intake.
