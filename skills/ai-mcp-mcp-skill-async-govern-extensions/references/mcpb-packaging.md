# MCPB packaging (MCP Bundles)

Source: the primary-source review of
`modelcontextprotocol/mcpb` recorded in the Apps skill's
`references/primary-sources.md` §4. Licence: the transition
licence (new code/specification Apache-2.0, documentation
CC-BY-4.0, pre-transition contributions without relicensing
consent remain MIT). Volume: `MANIFEST.md` ~500 lines + `CLI.md`
+ examples — a packaging reference, homed here (and cited by the
registry install story), not a standalone authoring skill.

## The shape

- A bundle is a `.mcpb` file: a zip carrying a `manifest.json`.
  The spec  is the repo's `MANIFEST.md`; the CLI is
  `mcpb init` / `mcpb pack`.
- **Project servers use `server.type: "binary"`** with the
  compiled executable under `server/`. The node / python / uv
  bundle shapes upstream demonstrates are not project shapes —
  project servers are compiled Rust binaries, and a bundle that
  ships an interpreter payload for a Rust server is the wrong
  artefact.

## The runtime-served rule

A surface the server serves at runtime is **never a bundle
asset**. The Apps case is the worked example: the `ui://` page
is rendered at read time by the server inside the bundle; the
bundle carries the binary, not the page. The same rule covers
any future Tasks/Skills surface: packaging transports the
server; the server produces its surfaces live. A bundle whose
contents duplicate a runtime-served surface will drift from it,
and drift between the shipped copy and the live surface is a
defect, not a convenience.

## Conformance

MCPB carries no scored or dedicated conformance scenarios
(SEP-1730: extensions are `not_scored`; packaging has no
scenario tree). The project proof that substitutes, when a
bundle is first produced: a pack-and-load check — `mcpb pack`
succeeds, the archive unpacks to exactly the manifest-declared
shape, the declared binary runs from the unpacked tree, and
(for an Apps-carrying server) its protocol proof passes against
the bundled binary, not only the dev-tree one.

## Manifest v0.4 detail, tooling, and distribution gates

Provenance: detail adapted 2026-12-20 from Anthropic's
build-mcpb skill (anthropics/claude-plugins-official,
plugins/mcp-server-dev/skills/build-mcpb); licence not stated
in the skill artefact itself (repo-level Apache-2.0 per grill
census, unverified in the artefact). The substance below is
restated in project terms; where project discipline is stricter
than the source, the project rule governs.

### Install-time configuration in the manifest

- A manifest at version 0.4 may declare a `user_config` block:
  the settings the host collects from the installer at install
  time and presents through its own configuration UI. Each key
  carries its own type, title, description, and, where the
  field allows, a default and a required flag. A directory-typed
  key, for instance, is how a bundle asks the host to offer a
  folder choice rather than expecting a hand-typed path.
- The launch description under `server.mcp_config` is literal:
  the host spawns exactly the stated command, arguments, and
  environment. Two substitutions are expanded inside it.
  `${__dirname}` resolves to the directory the bundle was
  unpacked into, so entry points and bundled files are named
  relative to the bundle itself. `${user_config.<key>}`
  resolves to the installer's value for that declared
  `user_config` key. Nothing else is rewritten on the server's
  behalf — an environment name in `mcp_config` reaches the
  process exactly as written, with no prefix added.
- Marking a `user_config` key `sensitive: true` tells the host
  to keep that value in the operating system's keychain rather
  than in plain configuration. That is a host behaviour, not an
  project credential home. Project secrets live in the project
  vault (the workstation `pass` / Secure Vault), so a bundle that declares
  sensitive `user_config` keys is a named exception, recorded
  as such — never the default shape for a project server.

### No sandbox: the eligibility gate

A bundled server is an ordinary local program. The format
provides no containment: the manifest carries no permissions
block, the host enforces no filesystem or network scoping, and
the process runs with the full privileges of the user who
installed it. Any confinement a bundled server needs — path
validation, spawn allowlisting, least-privilege behaviour —
must be built into the server itself.

That fact is a project gate, not a footnote. A project bundle
is produced only for a server that already meets the Tiger
Style MCP standard () on its own merits, and the
pack-and-load conformance proof in the section above is
mandatory before any distribution: a bundle that has not been
packed, unpacked, and run from its unpacked tree is not
shipped, however clean the dev-tree build looks.

### Pinned tooling

The upstream packaging pipeline reaches for its tools
unpinned — invoking the packaging CLI through a floating
`npx @anthropic-ai/mcpb …` call and vendoring dependencies
with unpinned `pip install` steps. Neither is project practice.

- The `mcpb` CLI is used from a pinned, hash-verified install:
  a named version, installed once, its integrity checked
  against a recorded hash before it packs or validates
  anything. A floating fetch-and-execute invocation never
  touches a project bundle.
- Manifest validation pins a versioned schema. The schema
  reference in a project manifest names a fixed schema
  version; it never points at a mutable-branch URL, whose
  target can move under a validation that already passed.

### Signing posture

Project bundles are unsigned until the root ceremony — the
same posture the project takes for skill signing. The upstream
pipeline's signing step (`mcpb sign`) is recorded here as
available-not-used: the capability exists, its use waits on
the ceremony, and no project bundle is signed, or described as
signed, before then.
