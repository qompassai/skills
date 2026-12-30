# Touch map — github-personal

Call the GitHub REST API on the user's personal GitHub account (login PhaedrusFlow, probed 2026-12-01) via the bundled authenticated helper bin/gh.py, including the Git Data API push route under per-push discipline (D-1304).

mcp_servers:
  - none — method/discipline skill; no MCP server is named in the bundle
mcp_tools:
  - none — no MCP tool is invoked by this skill
binaries:
  - bin/gh.py — bundled helper in this skill (machine: hatch), invoked as `bin/gh.py METHOD /path [--data JSON] [--paginate]`; python3 script importing /opt/hatch/skills/skill-creator/bin/dynamic_credentials.py for surrogate credential attachment
paths_read:
  - local files named in a push manifest / the local tree being pushed via the Git Data API (path per task)
paths_written:
  - repos, files, PRs and issues on the personal GitHub account via the API; Git Data API blobs/trees/commits/refs for a push, verified byte-identical by remote read-back
processes_services:
  - none — no unit, process or port
sibling_skills:
  - fleet-git-wip-guard (SK-0250)
external_services:
  - api.github.com — GitHub REST API, HTTPS; auth via the stored custom.github-personal connector credential (surrogate hsurr:* values only, sent only to api.github.com), never secret values

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, bin/gh.py, evals/files (push-manifest, request)
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-08)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: python3
      provisioned_by: flake
      flake_attrs: python3
