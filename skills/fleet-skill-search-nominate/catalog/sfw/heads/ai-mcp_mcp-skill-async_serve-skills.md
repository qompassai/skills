---
name: ai-mcp-mcp-skill-async-serve-skills
description: >-
  Serve Agent Skills over MCP (the io.modelcontextprotocol/skills
  extension, SEP-2640, Final SEP at Beta lifecycle stage):
  skills as resources under skill:// URIs, enumeration via
  skills/list, fetch via skills/get, optional directory reads
  via resources/directory/read, per-file SHA-256 digests in
  sha256:{hex} form, verbatim-frontmatter manifest entries, and
  the identity rule that a served skill is identified by the
  pair server-identity + URI, never the URI alone. This is the
  authoring skill for the registry T2 serving build. Use when
  building, reviewing, or ruling fit for skills-serving on any
  fleet MCP server. Trigger keywords: Skills over MCP, SEP-2640,
  io.modelcontextprotocol/skills, skill://, skills/list,
  skills/get, serve skills, registry T2.
metadata:
  origin_lane: qompassai
  content_label: sfw
---


# Skills over MCP — the project serving discipline (SEP-2640)

One job: when a fleet server serves skills, it serves them the
way SEP-2640 specifies and this skill disciplines — as resources
under `skill://` URIs, enumerated and fetched through the
extension's own methods, every file digest-pinned, every
manifest entry carrying the skill's frontmatter verbatim, and
every served skill identified by *which server* served it as
well as by its URI.

**Stated plainly: no project server serves skills yet.** Building
one is the registry T2 lane's work, and this skill is that
lane's authoring discipline — written ahead of the build
(build-ahead doctrine), from the firsthand primary-source
review, so the T2 build starts from a standard. Never present
skills-serving as existing capability. The project's skills today
live on disk under `~/workspace/custom-skills/` and are censused
by gunsmith; serving them over MCP ADDS a distribution mechanism
beside the disk tree (§6) — it does not move, replace, or
re-home a single skill file.

Sources of record: the primary-source review of
`modelcontextprotocol/ext-skills` in the sibling Apps skill
(`~/workspace/custom-skills/ai-mcp-mcp-app-async-author-app-surfaces/references/primary-sources.md`
§2) — spec `specification/beta/skills.mdx` (966 lines),
machine schema (TypeScript + generated JSON), decision log and
rationale docs. Licence: Apache-2.0; this skill's text is
re-derived into project wording, never copied, except for
protocol identifiers, method names, and field names (facts, not
expression). SEP-2640 is a **Final SEP** whose extension sits at
the **Beta lifecycle stage** — stable enough to build the T2
serving lane against, young enough that the lane's record names
the spec revision it built against and re-checks for drift at
landing. Where this skill and the spec ever disagree, the spec
governs and the disagreement is named, not silently resolved.

## References index

Load this body first; open references on demand.

- `references/serving-pattern.md` — the serving pattern in
  depth: the capability shape (including the optional
  `directoryRead`), the manifest entry's construction from a
  skill directory, digest computation, the `skills/get` payload
  shape, and the era-guard audit a serving build performs
  first (the extension rides the same Resources primitive as
  Apps).
- `references/conformance-skills.md` — the acceptance mapping in
  depth: the conformance repo's dedicated server and client
  skills scenarios (enumeration, manifest, directory,
  capabilities, verification, no-prefetch, negative cases), what
  each asserts, their status under SEP-1730, and the project
  proof that substitutes until a suite run exists.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-async-serve-skills/SKILL.md (~3595 est. tokens)
- references/conformance-skills.md — 3085 bytes
- references/serving-pattern.md — 2915 bytes
- skill.yaml — 889 bytes
