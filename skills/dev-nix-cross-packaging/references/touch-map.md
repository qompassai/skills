# Touch map — dev-nix-cross-packaging

What this skill touches across the project, in the exemplar's shape.
Paths use $-variable form where one exists.

mcp_servers:
  - none named in the bundle text
mcp_tools:
  - none named in the bundle text
binaries:
  - nix
  - file
paths_read:
  - $PWD/flake.nix, flake.lock, nix/package.nix (the app repo under packaging)
  - the framework skill's project tree (read for its toolchain needs)
paths_written:
  - flake.nix, flake.lock, nix/ in the app repo; build outputs under result/ and the Nix store
processes_services:
  - nix build and check processes during gate runs; no long-lived services
sibling_skills:
  - dev-nix-fullstack-build-apps (general Nix shape)
  - dev-nix-flake-foundry-scaffold (flake scaffolding)
  - dev-nix-flake-bump-inputs (deliberate input bumps)
  - dev-nix-tiger-style-apply-tiger-style (the code standard)
  - the framework skill of the app being packaged (its build stays the route of record)
external_services:
  - the configured Nix binary cache and the nixpkgs source, both free/public

dynamic_loading:
  default: shell, editor, nix
  on_condition: pkgsCross toolchains load only for a cross build; androidenv loads only when an Android environment shell is composed

provenance:
  generated_from: bundle text (authored for this programme)
  sources: SKILL.md, skill.yaml, references/framework-docs.md
  date: 2026-12-30
  verification: self-reported at authoring; central resolution check by the programme
