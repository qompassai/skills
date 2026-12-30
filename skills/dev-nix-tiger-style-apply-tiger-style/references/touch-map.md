# Touch map — dev-nix-tiger-style-apply-tiger-style

Tiger Style authoring/review guide for Nix: contract-first, bounded, safety-first code work in the user's project tree, using the Nix toolchain named in the bundle.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - nix — evaluation/build of flakes, packages, NixOS and Home Manager modules
  - nixfmt — the RFC 166 official formatter (bundle frontmatter)
  - nil / nixd — language servers (bundle frontmatter: lsp: nil,nixd)
  - nix-debug-adapter — DAP debug adapter (bundle frontmatter)
paths_read:
  - $HOME/workspace/custom-skills/dev-nix-tiger-style-apply-tiger-style/SKILL.md and references/ (machine: hatch) — the skill bundle itself, read to apply the guide
  - the working project's Nix source files (machine: hatch or primo — wherever the agent is invoked; no fixed project path is named in the bundle)
paths_written:
  - the working project's Nix source files (machine: hatch or primo — wherever the agent is invoked; no fixed project path is named in the bundle)
processes_services:
  - nil / nixd language-server processes and the nix-debug-adapter DAP process, as configured in the user's diver config (lsp/nil_ls, lsp/nixd_ls, lua/dap/nix)
sibling_skills:
  - none
external_services:
  - none — no external service is called; documentation/source URLs in the references are reading matter only

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md + skill.yaml + references/ of the bundle (read on hatch); subject knowledge of the named toolchain/platform; no live primo probe in this batch
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-03)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: nix
      provisioned_by: host
      note: the provisioning substrate itself; host-provided
    - binary: nixfmt
      provisioned_by: flake
      flake_attrs: nixfmt
    - binary: nil
      provisioned_by: flake
      flake_attrs: nil
    - binary: nix-debug-adapter
      provisioned_by: flake
      flake_attrs: nix-debug-adapter
      note: CURED 2026-12-21 by the project overlay: no attr in nixpkgs pin efdebbee251d09c87c475cbae68acb32e5dee5ec provides a Nix debug adapter — `nix-debug-adapter` verified absent by attr lookup at the pin (`nixd`/`nil` exist but are language servers, not debug adapters). Provisioned via project-overlay (hatch ~/workspace/custom-skills/project-overlay/pkgs/nix-debug-adapter.nix): nix-debug-adapter 0.1.0 from crates.io (buildRustPackage, hash-pinned), built and probed on primo (runs, rc 0; upstream 0.1.0 main is a stub printing `Hello, world!` — as shipped, not patched). Record: hatch ~/workspace/fleet-flake-overlay-20261221/RECORD.md.
    - binary: nixd
      provisioned_by: flake
      flake_attrs: nixd
