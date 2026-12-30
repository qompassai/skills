# Serving pattern in depth (SEP-2640)

Detail behind §2 of the body. Source: the primary-source review
of `modelcontextprotocol/ext-skills` recorded in the Apps
skill's `references/primary-sources.md` §2 (spec
`specification/beta/skills.mdx`, 966 lines; machine schema in
TypeScript with a generated JSON form; decision log and
rationale docs in the repo). Re-derived project wording;
protocol identifiers, method names, and field names are facts,
not expression.

## Capability shape

- Extension id: `io.modelcontextprotocol/skills`.
- SEP-2640 is a Final SEP; the extension's lifecycle stage is
  Beta. Build against a named revision; re-check for drift at
  landing and record the check.
- The optional `directoryRead` capability gates
  `resources/directory/read`. Declare it only when implemented.

## The manifest (`skills/list`)

- One entry per served skill.
- Each entry carries the skill's frontmatter **verbatim** — the
  manifest is a republication of the skill's own self-description,
  not a summary of it. Any field the server adds is the server's
  (URI, digests), never an edit to the author's fields.
- Enumeration is the discovery contract: a client must be able
  to decide fetch/no-fetch from the manifest alone. (The
  conformance no-prefetch scenario exists precisely to prove
  clients are not forced to fetch to decide — and servers are
  not to design manifests that force it.)

## The fetch (`skills/get`)

- Returns the skill's files. Every file carries a SHA-256 digest
  in `sha256:{hex}` form.
- Digests are computed over the exact served bytes. A consumer
  recomputes; a server never asks to be trusted.
- Per-file granularity is load-bearing: body-first loading
  (SKILL.md first, references on demand) is the project's
  consumption convention, and a single-blob fetch defeats it.

## Directory reads

`resources/directory/read` (behind `directoryRead`) lets a
client walk a served skill's resource tree structurally —
listing a skill's references before fetching any. For the
project's multi-file skills this is the difference between
discovering a reference exists and guessing its name.

## Identity

A served skill's identity is the pair **server-identity + URI**.
Neither half suffices: URIs are not globally unique across
servers, and a server identity without the URI names a
catalogue, not a skill. Provenance, caching, and trust decisions
key on the pair.

## Host consent (detail behind §4)

The consumer-side half of the pattern. The contract is
specified in §4 of the body; this is its substance in one
place for the first consumer lane that implements it.

- **Runtime declaration first.** A host executes a served
  skill's scripts only under an explicit runtime declaration
  it holds: a stable runtime name, an extension allowlist,
  and the script paths in scope. No declaration, no
  execution — default deny.
- **Approval is digest-bound.** An approval names the served
  skill by its identity pair (server-identity + `skill://`
  URI, above) and the per-file `sha256:{hex}` digests from
  the `skills/get` response. Recompute on use: a digest that
  no longer matches the served bytes is a lapsed approval,
  not a warning.
- **Two ceilings, no floors.** The skill's own
  `allowed-tools` declaration and the host's policy each cap
  what may run; a restriction at either level always applies,
  and a grant at one level never lifts a restriction at the
  other.

Status, stated the way the body states it: specified, not
built. No project host consumes served skills yet, so nothing
enforces this today; the first consumer lane carries the
implementation as its own discipline.

## The per-server record shape (detail behind §7)

Every skills-serving lane — fit or no-fit — lands one entry
in its commissioning record carrying:

- **Fit verdict** — FIT or NO-FIT, with the §1 reason either
  way.
- **Served set** — each skill named by the full identity pair
  (server identity + `skill://` URI), and the spec revision
  built against (SEP-2640's Beta-stage drift check, named).
- **Base commit** and **branch** — in the server's primo
  mirror (local commits only; no pushes, no /opt refreshes —
  those are separate acts).
- **Gate numbers** — the §5 proof results (including the
  digest recomputation count: files checked, mismatches
  found), the conformance mapping's per-scenario disposition,
  battery counts, and the clippy/fmt verdicts, as run, on the
  machine they ran on.
- **Degradation proof** — the unnegotiated session's surface
  compared against the pre-serving server (the comparison
  actually performed, not asserted by design), and the
  served-vs-disk digest equality proving §3's no-fork rule.

## Era-guard audit (do first)

The extension rides the Resources primitive, so the Apps
pilot's guard fix is a precondition, and the extension's own
methods join the audit: `skills/list`, `skills/get`, and
`resources/directory/read` (where declared) must be forwarded
by the guard to the handler, shape-validated like `tools/call`.
A serving build that skips the audit fails silently at the
guard layer, not in its handler — the exact failure class the
pilot cured for `resources/list` / `resources/read`.
