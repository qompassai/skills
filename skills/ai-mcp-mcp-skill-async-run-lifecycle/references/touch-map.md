# Touch map — ai-mcp-mcp-skill-async-run-lifecycle

What this skill touches across the project, extracted from the
bundle's own text. Paths use $-variable form wherever a variable
form exists (path-variable convention, 2026-12-20) and are
machine-named (hatch / primo) where a concrete path remains.

mcp_servers:
  - ai.qompass/bacchetta
mcp_tools:
  - none named in the bundle text
binaries:
  - bacchetta
paths_read:
  - none named in the bundle text
paths_written:
  - $HOME/.GH/Qompass/bacchetta (machine: primo)
  - /opt/<name>/bin (machine: primo)
  - /opt/bacchetta/bin/bacchetta (machine: primo)
processes_services:
  - none named in the bundle text
sibling_skills:
  - a2a-agent-cards-author (SK-0001)
  - ai-mcp-mcp-app-async-author-app-surfaces (SK-0002)
  - ai-mcp-mcp-client-async-maintain-sf-client (SK-0003)
  - ai-mcp-mcp-skill-async-apply-tiger-style (SK-0004)
  - ai-mcp-mcp-skill-async-author-server-instructions (SK-0005)
  - ai-mcp-mcp-skill-async-develop-bacchetta (SK-0006)
  - ai-mcp-mcp-skill-async-develop-phlow (SK-0010)
  - ai-mcp-mcp-skill-async-develop-pratique (SK-0011)
  - ai-mcp-mcp-skill-async-develop-twilight (SK-0012)
  - ai-mcp-mcp-skill-async-govern-extensions (SK-0013)
  - ai-mcp-mcp-skill-async-serve-skills (SK-0015)
  - ai-mcp-mcp-skill-async-validate-server-contract (SK-0016)
  - ai-mcp-mcp-skill-async-verify-publish (SK-0017)
  - ai-mcp-mcp-skill-over-mcp-async-operate-ache (SK-0032)
  - ai-mcp-mcp-skill-over-mcp-async-operate-netorare (SK-0039)
  - ai-mcp-mcp-skill-over-mcp-async-operate-vongola (SK-0046)
  - ai-mcp-mcp-task-async-author-task-surfaces (SK-0056)
  - ai-mcp-mcp-tool-async-profile-annotations (SK-0057)
  - dev-lua-rose-nvim-develop (SK-0144)
  - dev-rust-cargo-publish-crates (SK-0174)
  - dev-rust-tiger-style-apply-tiger-style (SK-0204)
  - fleet-git-wip-guard (SK-0250)
  - fleet-hyperfine-benchmark (SK-0251)
  - fleet-record-gate-check (SK-0263)
  - fleet-repo-apply-standard (SK-0264)
  - fleet-sessions-diagnose (SK-0267)
  - fleet-skill-search-nominate (SK-0271)
  - fleet-skills-write (SK-0275)
  - fleet-state-verify (SK-0276)
  - models-gate-run (SK-0504)
  - models-gguf-radar-scan (SK-0505)
  - phlow-patterns-consult (SK-0514)
  - security-file-intake-screen (SK-0524)
external_services:
  - none named in the bundle text

provenance:
  generated_from: bundle text (text-extracted)
  sources: SKILL.md
  date: 2026-12-20
  verification: author spot-verified 2026-12-20 (batch mechanical-01 sample)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: bacchetta
      provisioned_by: mcp-server
