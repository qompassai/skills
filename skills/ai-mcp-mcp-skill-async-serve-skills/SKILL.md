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
  domain: software-development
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

## 2. The serving pattern, step by step

1. **Advertise the extension.** Declare
   `io.modelcontextprotocol/skills` in the server's extension
   capabilities, with `directoryRead` present only if the
   server actually implements `resources/directory/read`
   (step 5). Modern-era-only (D-113, protocol 2026-07-28);
   never implement a pre-2026 negotiation shape.
2. **Serve each skill as a resource under a `skill://` URI**
   — its `SKILL.md` and references as a resource tree riding
   the ordinary Resources primitive. There is no
   skills-specific transport.
3. **Enumerate with `skills/list`.** One manifest entry per
   served skill, each carrying the skill's **frontmatter
   verbatim** — never paraphrased, truncated, or re-derived;
   a consumer deciding whether to fetch reads exactly what
   the author wrote.
4. **Fetch with `skills/get`.** The fetch returns the
   skill's files with **per-file SHA-256 digests** in
   `sha256:{hex}` form. The digest is the verification
   contract, and the project proof (§5) recomputes every one
   independently rather than trusting the manifest.
5. **Directory reads are optional and declared.** Where the
   server supports `resources/directory/read`, a client can
   walk a served skill's tree; where it does not,
   `skills/get` is the whole fetch surface. Either shape is
   conformant — an *undeclared* capability that half-works
   is not. The project default is to implement it: project
   skills are multi-file, and body-first loading needs the
   walk.
6. **Body-first loading is the consumption contract.** The
   `SKILL.md` body loads first, references open on demand.
   The serving shape must make that possible — per-file
   fetch, not one concatenated blob — or the 64%-deferral
   the convention banks is lost in transit.
7. **Identity is a pair, never a URI alone.** A served
   skill's identity is **server-identity + URI**. Two servers
   may serve the same `skill://` URI with different bytes; a
   consumer that keys trust, caching, or provenance on the
   URI alone will silently conflate them. Every project
   consumer surface (and every record, §7) names both halves.

## 3. Structural degradation — the serving form

**A client that does not negotiate the extension loses
nothing it ever had.** Skills-serving adds methods beside the
server's existing surface; no existing tool, resource, or text
result changes shape because serving exists. And the disk tree
remains a complete distribution channel in its own right: the
served bytes are the disk bytes (digest-provable, §2 step 4),
so disk and MCP consumers hold the same skill — serving is a
second route to the same artefact, never a fork. A build in
which served skills can drift from the on-disk skills of
record fails this gate: the T2 build serves *from* the tree
(or a digest-checked snapshot), never a second copy.

## 4. Era-guard note

This extension rides the same Resources primitive as Apps, and
therefore the same era-guard fix (Apps skill §5): before the
pilot, the guard answered `resources/list` / `resources/read`
itself with `-32601`, and no resource could reach the SDK. A
serving build audits the guard's forward list *first* — the
resources methods and the extension's own `skills/list` /
`skills/get` (and `resources/directory/read` where declared)
must reach the handler, shape-validated the way the guard
already validates `tools/call`.

**Host-side consent: the contract is specified here; the
enforcement is not built.** The upstream discipline includes
host behaviour — per-skill approval before a host installs or
runs a served skill, and fresh consent for nested skills. As
first recorded, that consent was noted, not built: no project
host consumes served skills yet, so it bound no build. The
2026-12-29 skills grill (M4-A) fills the shape in: the
contract below is the design of record and binds the **first
future project consumer** of served skills, whose lane
implements it and names it in its record. Until such a
consumer exists it is a specified discipline, not an enforced
one. Detail: `references/serving-pattern.md`, "Host consent".

1. **Default deny, on an explicit runtime declaration.** A
   host does not execute a served skill's scripts unless it
   holds an explicit runtime declaration: a stable runtime
   name, an extension allowlist, and the script paths in
   scope. No declaration means no execution — a runtime is a
   named, stable identity, never an ambient interpreter, and
   holding one grants nothing by itself.
2. **Approval binds to identity and digests.** Any approval
   binds to the served skill's identity — the pair
   server-identity + `skill://` URI (§2 step 7) — and to the
   per-file SHA-256 digests the `skills/get` response already
   carries (§2 step 4). An edited script carries a different
   digest, so a prior approval no longer matches it and
   lapses automatically; the project's existing digest
   machinery is the binding — no new fingerprint machinery.
3. **Restrictions at either level win.** A skill's own
   `allowed-tools` declaration and the host's policy are both
   ceilings, never floors: the narrower governs, and neither
   level's silence or grant widens the other.

It is recorded here so no serving lane mistakes its absence
from the server pattern for absence from the system.

## 5. Conformance acceptance

Under SEP-1730, protocol extensions are `not_scored` in the
frozen requirement sets; the conformance repo nonetheless
carries **dedicated server and client skills scenarios**
(full mapping in `references/conformance-skills.md`).
`not_scored` does not mean unproven: the project proof
substitutes, and the substitution is named.

A serving build is done when **all** of these pass, with the
numbers recorded (§7):

1. **The dedicated scenarios, named and mapped** — per
   scenario, the record states whether it ran against the
   official harness (a separate harness act; project servers
   are stdio and era-guarded) or is covered by the project
   proof below, and never claims a suite run that did not
   happen.
2. **The project protocol proof** — a scripted stdio client
   driving the real binary, in the Apps proof's shape:
   `skills/list` returns the fixture set with frontmatter
   byte-equal to each fixture's on-disk `SKILL.md`;
   `skills/get` returns every file of a multi-file fixture
   skill, and **every digest recomputes** against the served
   bytes; a body-first fetch succeeds without fetching the
   rest; the adversarial half — a tampered fixture file's
   digest mismatch is *detectable by recomputation*, an
   unknown `skill://` URI is a typed refusal, and an
   unnegotiated client sees the server's pre-serving surface
   unchanged (§3).
3. **The server's full battery** green — or set-compared
   against a documented pre-existing failure baseline with
   the delta named — and clippy `-D warnings` clean,
   `cargo fmt --check` clean, where the server is Rust.

## 6. Standing rule — extension adoption is additive; conversion is trial-and-compare

(user discipline addendum, 2026-12-09 21:07 PT: "if it
makes sense to change tool calls to extensions/tasks/etc with
the mcp app please trial and compare first." This rule binds
the whole extensions-skill family; every family skill
carries it.)

- **Additive by default.** Adopting an extension (Skills, Apps,
  Tasks, or any sibling) ADDS a mechanism beside the existing
  one; an existing tool call, surface, or workflow keeps its
  current shape unless a conversion decision (below) replaces
  it. Concretely here: serving adds a distribution route beside
  the disk tree; the tree, gunsmith's census, and every on-disk
  consumer keep working exactly as before.
- **Conversion requires a trial-and-compare, first.** Before
  any existing tool call or workflow is CONVERTED to an
  extension mechanism — a plain `tools/call` becoming a Task
  (`resultType: "task"`, SEP-2663), a text result becoming
  App-only, a disk-read skill load becoming a served-only load
  — the two shapes run on the SAME workload and are compared
  on, at minimum: **correctness** (same result, or the
  difference named), **latency and round-trips**,
  **client-visible behaviour** (negotiating vs non-negotiating
  client — including the §3 degradation property), and
  **failure modes** (error, timeout, disconnect).
- **The comparison is recorded BEFORE the conversion**, in the
  lane's record, and the conversion happens only where the
  comparison favours it. A conversion with no recorded
  comparison is not completed; it is reverted or held.
- **The evidence artefact is the comparison harness**: the
  family templates ship a two-shape runner plus a record table
  (workload, shape A, shape B, the four axes, the verdict) as
  gate tooling, and a conversion decision cites that harness's
  output by name. Until the harness lands, the comparison is
  run by hand in the same table shape and the record says so.

## 7. The per-server record shape

Every skills-serving lane — fit or no-fit — lands one entry
in its commissioning record carrying: the **fit verdict**
with its §1 reason; the **served set**, each skill named by
the full identity pair, plus the spec revision built against;
**base commit** and **branch**; the **gate numbers** (§5 proof
results including the digest recomputation count, the
conformance mapping's per-scenario disposition, battery
counts, clippy/fmt verdicts, as run, on the machine they ran
on); and the **degradation proof** (unnegotiated surface
compared against the pre-serving server, and served-vs-disk
digest equality). The full shape is in
`references/serving-pattern.md`, "The per-server record shape".

## 8. Portraying the architecture — two doors, not stations

Any diagram, animation, page, or briefing that shows how
harness, skills, skills over MCP, MCP, extensions, adapters,
and tasks fit together is held to this model. Never lay the
elements out as sequential stations (Skills → Skills over
MCP → MCP): that implies every task flows through all three
and places served skills before the MCP layer they ride on.

- **Skills are one step with two doors** — the base path of
  an agent loading a skill from its local tree, and skills
  over MCP as the other door: a *delivery route* to the same
  artefact (§3), never a stage between skills and MCP.
- **Layers, not a pipeline** — the harness/host is the frame;
  MCP is the layer underneath; extensions are badges on that
  layer, never stations; adapters stand at seams, never in
  the middle.
- **Verify every element against its primary source before
  portraying it**, cite the source each caption stands on,
  and label project practice as project practice. The static
  and reduced-motion forms state the same model.
- **Pre-presentation check.** Trace one task through the
  portrayal. If the trace implies the task passes through
  elements it never touches, or orders an element before a
  layer it depends on, the portrayal fails and is rebuilt to
  this section.

The model in depth is in `references/portrayal-model.md`.

## References

Load this body first; open a detail file with `muse.read`
when its subject is the work in hand.

- `~/workspace/custom-skills/ai-mcp-mcp-skill-async-serve-skills/references/serving-pattern.md`
  — the serving pattern in depth: capability shape, manifest
  construction, digest computation, the `skills/get` payload
  shape, the host-consent contract (§4), and the era-guard
  audit. Open it when building or reviewing an implementation.
- `~/workspace/custom-skills/ai-mcp-mcp-skill-async-serve-skills/references/conformance-skills.md`
  — the acceptance mapping in depth: the conformance repo's
  dedicated server and client skills scenarios, what each
  asserts, their status under SEP-1730, and the project proof
  that substitutes. Open it when proving a build against §5.
- `~/workspace/custom-skills/ai-mcp-mcp-skill-async-serve-skills/references/portrayal-model.md`
  — the §8 portrayal model in depth. Open it when portraying
  the architecture.

## Guardrails

- Preconditions: the fit test (§1) has been run for the server in question; the served set is enumerated live (skills/list) before any claim about what is served rests on it.
- Forbidden: identifying a served skill by URI alone; serving bytes that differ from the canonical tree without the digest check naming it; a second serving shape beside the SEP-2640 pattern for the same server.
- Stop conditions: skills/list and the canonical tree disagree on a skill's bytes or presence and the snapshot state cannot be established — stop and name it.
- user-escalation acts: adopting skills-serving on a new server family, and changing the serving contract, stay user rulings.

## Outputs

- Artefacts: the serving implementation or review for the target server, plus the per-server record in the §7 shape.
- Homes: the target server's own tree; served bytes come from the canonical skill tree, never from a copy kept by this skill.
- Formats: SEP-2640 shapes — skill:// URIs, skills/list and skills/get, per-file digests in sha256:{hex} form, verbatim-frontmatter manifest entries.
- Verification: the §5 conformance acceptance — a live skills/list / skills/get round trip whose digests match the canonical files hash for hash.
- Failure output: the failing scenario named with the live response; serving is not claimed on a failed acceptance.
