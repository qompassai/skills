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
  fleet MCP server, and when portraying or explaining how
  skills, skills over MCP, MCP, extensions, adapters, tasks,
  and the harness fit together in any diagram, animation,
  page, or briefing. Trigger keywords: Skills over MCP, SEP-2640,
  io.modelcontextprotocol/skills, skill://, skills/list,
  skills/get, serve skills, registry T2.
allowed-tools: Read Grep Glob Bash Write Edit
compatibility: Requires a fleet MCP server with the skills-serving build (gunsmith of record installed at primo /opt/gunsmith) for live serving probes.
metadata:
  origin_lane: qompassai
  content_label: sfw
---


# Skills over MCP — the project serving discipline (SEP-2640)

Two jobs. When a fleet server serves skills, it serves them
the way SEP-2640 specifies and this skill disciplines — as
resources under `skill://` URIs, enumerated and fetched
through the extension's own methods, every file digest-pinned,
every manifest entry carrying the skill's frontmatter
verbatim, and every served skill identified by *which server*
served it as well as by its URI. And when the architecture is
portrayed, it is portrayed to the model in §8: skills as one
step with two doors, never as stations in a pipeline.

~~**Stated plainly: no project server serves skills yet.**~~
**Corrected 2026-12-19 (GQ-10, Rule 13): gunsmith serves skills
over MCP today** — SEP-2640 `skills/list` + `skills/get` with
`skill://` resources, implemented in primo
`~/.GH/Qompass/gunsmith/src/skillserve.rs` (935 lines, wired into
`server.rs`), landed in gunsmith commit `878ada8` ("gunsmith
0.4.0: Skills extension (SEP-2640)"), mirror HEAD `0ee21d2d`
(2026-12-19), installed at primo `/opt/gunsmith`. Skills-serving
is therefore an existing project capability with gunsmith as its
server of record; this skill remains the authoring discipline
for any server's serving surface, and its "registry T2
serving build" language is re-scoped to whatever gunsmith's
surface does not yet cover. Never present a *separate* serving
build as still owed without naming what gunsmith lacks. The project's skills today
live on disk under `~/workspace/custom-skills/` and are censused
by gunsmith; serving them over MCP ADDS a distribution mechanism
beside the disk tree (§6) — it does not move, replace, or
re-home a single skill file.

Sources of record: the primary-source review of
`modelcontextprotocol/ext-skills` in the sibling Apps skill
(`~/workspace/custom-skills/ai-mcp-mcp-app-async-author-app-surfaces/references/primary-sources.md`
§2) — spec `specification/beta/skills.mdx`, machine schema,
decision log and rationale docs. Licence: Apache-2.0; this
skill's text is re-derived into project wording, never copied,
except for protocol identifiers, method names, and field names
(facts, not expression). SEP-2640 is a **Final SEP** whose
extension sits at the **Beta lifecycle stage** — the lane's
record names the spec revision it built against and re-checks
for drift at landing. Where this skill and the spec ever
disagree, the spec governs and the disagreement is named.

## 1. The fit test — when a server serves skills

A server is a skills-serving candidate when **all** hold:

1. It has a **defined skill set to distribute** — a bounded
   catalogue it is the natural home for (the registry T2 case:
   the project's own skill library, served by the registry-side
   server rather than read from each consumer's disk).
2. Its consumers are **MCP clients that cannot read the disk
   tree** — remote or sandboxed clients for whom the file tree
   is not a distribution channel.
3. The served set is **read-only in shape**: skills are
   published artefacts here, not a collaborative editing
   surface. A design whose primary job is mutating served
   skills is a different build, not covered by this pattern.

**No-fit ruling:** a server whose consumers all share its disk
(the ordinary project case today) gains nothing from serving —
the disk tree plus gunsmith's census already distribute and
verify. Record the no-fit verdict with its reason in the
server's record (§7). Serving is commissioned by the T2 lane
for the registry case, not adopted per-server by momentum.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-async-serve-skills/SKILL.md (~4543 est. tokens)
