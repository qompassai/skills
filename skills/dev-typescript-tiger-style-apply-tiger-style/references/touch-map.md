# Touch map — dev-typescript-tiger-style-apply-tiger-style

Tiger Style authoring/review guidance for TypeScript: it reads and edits TypeScript source files in the working project and gates them with the language toolchain below; it drives no MCP server. 

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - typescript-language-server (ts_ls) — run by Neovim against the TypeScript 6.x API, or TypeScript 7's bundled native language server — LSP
  - deno_ls — language server for Deno projects, run by Neovim
  - biome — on PATH — formatting and linting gate
  - node / deno — the project runtimes the code under review runs on
  - Node DAP adapter — debugging adapter wired in Diver (lua/dap/node)
paths_read:
  - working project's TypeScript sources and project configuration (tsconfig, package.json, committed lockfile) (machine: hatch or primo — whichever hosts the project being worked on)
  - $HOME/.config/nvim/ (machine: primo) — the user's Diver Neovim config supplying the LSP/formatter pairing, read as configuration
paths_written:
  - working project's TypeScript sources and project configuration (tsconfig, package.json, committed lockfile), edited in place (machine: hatch or primo, as above)
processes_services:
  - none — no daemon or service; the toolchain binaries run as one-shot processes
sibling_skills:
  - ai-mcp-mcp-skill-async-apply-tiger-style (SK-0004) — the MCP-family Tiger Style standard from the same Tiger Style family
external_services:
  - none — no external service is contacted; all gates run locally

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill.yaml, references/ (full Tiger Style guide and detail modules)
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-04)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  flake: flake.nix + flake.lock in the bundle root
  rows:
    - binary: deno_ls
      provisioned_by: flake
      flake_attrs: deno
    - binary: biome
      provisioned_by: flake
      flake_attrs: biome
    - binary: node
      provisioned_by: flake
      flake_attrs: nodejs
    - binary: Node DAP adapter
      provisioned_by: host
      note: editor-side debug adapter in the Diver config of record
    - binary: deno
      provisioned_by: flake
      flake_attrs: deno
    - binary: typescript-language-server
      provisioned_by: flake
      flake_attrs: typescript-language-server
