# Touch map — dev-nix-redteam-attack-code

What this skill touches across the project, in the exemplar's shape.
Paths use $-variable form where one exists and are machine-named
(hatch / primo) where a concrete path remains.

mcp_servers:
  - flake-foundry (scaffold_flake / verify_flake; deployment pending — by-hand route is the route of record until it lands)
mcp_tools:
  - scaffold_flake
  - verify_flake
binaries:
  - nix
  - nix-instantiate
  - grep
  - git
paths_read:
  - $HOME/workspace/custom-skills/dev-nix-flake-foundry-scaffold/references/kinds.json (hatch, when scaffolding by hand)
  - flake.nix and flake.lock in the target project dir
paths_written:
  - flake.nix, flake.lock, and project files in the target project dir (regular files only, never symlinks)
processes_services:
  - nix builds and checks run locally; heavy builds on primo go under the primo heavy broker (one global slot, 12 GiB floor)
sibling_skills:
  - security-engagement-govern-run (engagement scope and authorisation)
  - security-source-first-audit-run (evidence discipline)
  - dev-nix-tiger-style-apply-tiger-style (the standard findings are graded against)
  - dev-nix-testing-write-tests (the target's own gate, re-run after review)
  - dev-nix-fullstack-build-apps (the build shape under review)
external_services:
  - github.com (flake input fetching only, at the pinned revisions in flake.lock)

Red-team extra reference: references/threat-model.md — one probe row per threat class.

Dynamic tool loading: the minimal default surface is read-only —
SKILL.md, the touch map, and `nix flake metadata` / `nix eval` reads.
Build and check commands load only when the task names a target dir
and a gate to run; the flake-foundry MCP verbs load only if that
server is deployed; no other tools load by default.

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml
  date: 2026-12-29
  verification: self-reported (programme gate run)
