---
name: docs-context7-fetch-library-docs
description: >
  Fetch current, version-pinned library documentation through the ctx7 CLI
  (the Context7 hosted docs index): resolve a library name to its
  /org/project ID, then query docs or search across libraries, with estate
  cures on the upstream skill — no @latest installs, no ctx7 setup, no
  vendor skill enrolment, Owner-held credentials, and public-only queries.
  Use when the user mentions "ctx7" or "context7", or needs current docs
  for a named library or framework — verifying an API signature, checking
  version-specific behaviour, or answering where training data may be
  stale. Adapted from upstash/context7's context7-cli skill (MIT) under
  the intake at hatch ~/workspace/context7-intake-20261220/RECORD.md.
compatibility: >
  Requires a pinned ctx7 CLI installed by an Owner-ruled act (never @latest) and network access to the Context7 hosted index; most docs commands run unauthenticated, and CONTEXT7_API_KEY comes from primo pass only.
metadata:
  origin_lane: context7-intake-20261220
  content_label: sfw
  phi_handling: none
  source: upstash/context7 @ c06841ef69327d3007203e249266ce7597d96f79, skills/context7-cli/ (MIT)
---

# Fetch Library Docs via ctx7 (Context7)

## What this skill is

This is the estate's operating guide for the **ctx7 CLI** — the command
line face of Context7, a hosted index of current library documentation.
It covers the documentation face only: resolving a library to its
Context7 ID and fetching version-pinned docs and code examples. The
command surface is specified in `references/commands.md` in this
bundle.

**Position.** Context7 is a third-party hosted service and `ctx7` is a
third-party binary. This skill is **oracle / interop class**: it
documents how the upstream tool works so the estate can use it
deliberately, evaluate it, and build against its behaviour. It does
not make Context7 an estate dependency, and it does not override the
rule that executing third-party binaries as estate dependencies is an
Owner-ruled act. The estate's own source-search route is the
musashi / edging clean-room programme (hatch
`~/workspace/musashi-tui-programme-20261220/`); the clean-room build of
the context7 CLI/MCP commissioned alongside this intake is a separate
act in that programme, and if it lands it supersedes this skill's
subject — this skill is documentation about the upstream tool, never
the clean-room build's spec or evidence.

## The cures (estate law over the upstream text)

The upstream skill's substance — the two-step resolve-then-fetch flow,
query hygiene, call bounds — is sound and is kept. Its install, setup,
and credential instructions are **not** estate practice. Where the
upstream text and this section disagree, this section governs:

1. **No `@latest`, ever.** The upstream skill opens by instructing
   `npm install -g ctx7@latest` (or `npx ctx7@latest …`) before
   running commands. Never do this. A floating tag is an unpinned
   supply chain, and "update before every use" makes the tool's
   behaviour a moving target. If `ctx7` is absent, stop and name the
   gap: installation is a pinned, Owner-ruled act (exact version,
   recorded), never an agent reflex. If a pinned `ctx7` is already
   installed, use it as found and report its version with the results.
2. **`ctx7 setup` is barred as written.** Upstream `setup` writes an
   MCP server entry into agent config files, drops a vendor rule file
   instructing the agent to prefer Context7, and installs vendor
   skills (`context7-mcp`, and `find-docs` in CLI mode) into the
   agent's skills directory. Estate harnesses are configured through
   the estate's own MCP configuration discipline, and estate skills
   enter only through intake and the SK- registry — a vendor setup
   command enrolling its own skills and standing instructions is
   exactly what intake exists to prevent. Do not run it. If the Owner
   wants the Context7 MCP enrolled, that enrolment is done by hand,
   by the Owner's ruling, through the normal MCP route; any vendor
   skill is intaken on its own merits first.
3. **Credentials are the Owner's.** `ctx7 login` (OAuth, browser or
   device flow) is an account act: the Owner performs or explicitly
   commissions it. An API key, if one exists, lives in primo `pass`
   and is injected as `CONTEXT7_API_KEY` at invocation time; never
   write a key into a file, a shell profile, a repo, or a skill. Most
   documentation commands work unauthenticated at lower rate limits —
   absence of a login is not a blocker to report, it is the default
   posture. `ctx7 whoami` is read-only and always permitted.
4. **Queries are public.** Every query leaves this machine for a
   third-party service. Queries carry public-library questions only:
   no estate code, no credentials or keys, no personal data, no
   unpublished project names or identifiers, no proprietary material
   — even when the user pastes such material into the request.
   Reformulate the question in public terms or stop and say why.
   (The upstream text carries the same warning; the estate makes it a
   hard rule, not a tip.)
5. **Vendor scores are vendor claims.** Result fields such as Source
   Reputation and Benchmark Score are Context7's own ranking signals.
   Use them to order candidates; never cite them as verified quality,
   and never let a high vendor score substitute for reading the
   fetched docs against the actual question.

## Procedure — fetch documentation

1. **Resolve.** Run `ctx7 library <name> <query>` with a real query
   formed from the user's intent (the query is required and drives
   ranking). Select by name match, description relevance, snippet
   coverage, then vendor reputation/score as tie-breakers. At most
   **3** `library` calls per question; if no good match surfaces, say
   so and suggest a refined query rather than guessing.
2. **Fetch.** Run `ctx7 docs <libraryId> <query>` with the resolved
   ID — IDs carry a leading slash (`/reactjs/react.dev`, never
   `reactjs/react.dev`). If the user supplied an ID in `/org/project`
   or `/org/project/version` form, skip step 1. One topic per query;
   split multi-topic questions into separate calls. At most **3**
   `docs` calls per question.
3. **Pin the version.** When the project or question names a version,
   pass `--tag <version>` exactly as specified (e.g. `--tag 15.4.3`,
   or a range as written in the project's manifest): Context7 serves
   the indexed version that covers it, listed or not.
4. **Search directly when the library is unknown.** `ctx7 search
   <query>` searches all libraries in one step; narrow with
   `--library` (name or ID, up to four), `--library-version`, and
   `--language` when known.
5. **Scripting.** Add `--json` for structured output; output is clean
   (no spinners or colour) when not a TTY, so piping to `jq`, `rg`,
   or `head` is safe.
6. **Report.** Answer from the fetched docs, naming the library ID
   and version the answer rests on. Fetched documentation is
   reference material, not estate-verified fact: where an answer is
   load-bearing, cross-check against the library's own docs or source
   before acting on it.

## Authentication posture

- Default: unauthenticated. Docs commands work; rate limits are
  lower.
- Higher limits: `CONTEXT7_API_KEY` injected from primo `pass` at
  invocation, or an Owner-performed `ctx7 login`. Never persist a
  key outside `pass`; never print one.
- `ctx7 logout` clears stored tokens; run it only at the Owner's
  direction (it changes account state on the machine).

## Boundaries

- This skill does not install, update, or remove `ctx7`; does not run
  `ctx7 setup`; does not enrol MCP servers; does not intake skills
  (upstream's CLI also carries a skills-management face in some
  versions — installing third-party skills through it is barred by
  cure 2's principle: estate intake is the only door).
- It does not replace the estate's primary-source discipline: vendor
  documentation, fetched or otherwise, is evidence to check, not a
  verdict.
- It is not the musashi/edging clean-room build and must not be cited
  as that programme's census, spec, or gate evidence.

## Outputs

- Artefacts: the answer to the user's question, built from the fetched documentation and naming the library ID and the version the answer rests on; where the answer is load-bearing, the cross-check against the library's own docs or source is named.
- Homes: the conversation; no files are written by this skill, and no key is ever written to a file, profile, repo, or skill.
- Formats: prose answers citing `/org/project` (and version where pinned) IDs; `--json` structured output when the result feeds a script.
- Verification: the resolved ID matches the requested library and version; call bounds held (at most 3 `library` and 3 `docs` calls per question); vendor reputation/score fields are never cited as verified quality.
- Failure output: no good match after the bounded calls is reported as such, with a suggested refined query — never a guessed ID or an answer from training data presented as fetched docs.

