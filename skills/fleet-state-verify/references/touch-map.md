# Touch map — fleet-state-verify

State-verification discipline: check remote tips, local checkouts and the live machine/service directly before deciding, prove a frozen pool partition disjoint and exhaustive before slices of it are dispatched or claimed, and prove absence by the cited path, registry status and identity search before presenting a missing holding or registry-versus-disk gap. It touches git remotes, primo checkouts, the exact installed artefacts a claim relies on, the frozen pool list and claim files a partition is checked against, and the record of record and registry entry behind a missing-holding claim.

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - git — live remote reads / fresh fetch and log of the fetched tip, and local HEAD/dirty comparison
  - primo-ssh — $HOME/workspace/bin/primo-ssh (machine: hatch) where the live check is on primo; the bundle names the primo checkout as source of truth but no single probe binary
paths_read:
  - $HOME/.GH/<org>/<repo> (machine: primo) — the primo checkout, source of truth where it and a sandbox checkout disagree
  - the exact binary path a claim relies on (machine: primo or hatch, per claim) — probed for its own version report and build time/hash
  - the frozen pool list and the claim files naming each slice (machine: per programme) — read for the disjoint-and-exhaustive union check before dispatch, at re-derivation or takeover, and before a pool is called complete
  - the record of record and registry entry for a holding claimed missing (machine: per programme) — read for the exact cited path, the entry status and history, and the file or byte counts an identity search matches against
paths_written:
  - none — read-only verification; it writes no store (a board/report is presented in chat)
processes_services:
  - undetermined: the live service probed — it is whatever machine/service the claim under verification concerns, named per claim, not fixed by this skill
sibling_skills:
  - fleet-sessions-diagnose (SK-0267)
external_services:
  - git remotes of the repos named in the item under verification — host per repo, auth via the project's existing git credentials

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill.yaml
  date: 2026-12-24
  verification: bundle text read whole 2026-12-24

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: git
      provisioned_by: flake
      flake_attrs: git
    - binary: primo-ssh
      provisioned_by: host
      note: project script
