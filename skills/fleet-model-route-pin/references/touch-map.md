# Touch map — fleet-model-route-pin

Route ladder for reaching a pinned model/effort exactly or reporting PIN UNSERVED: it touches rose local serving and the Granite school server on primo, phlow role pins, cloud worker harnesses, and phlow's MCP face. Route facts are of record (verified 2026-11-10, not live-verified in this authoring).

mcp_servers:
  - phlow MCP server — stdio, `phlow serve` (route family 5 in references/ESTATE-ROUTES.md, of record, not live-verified)
mcp_tools:
  - phlow_run, phlow_status, phlow_check (via the phlow MCP face, of record, not live-verified)
binaries:
  - phlow — primo, invoked as `phlow run -c <config> -w <workspace> --trusted "<task>"` (of record)
  - cloud harness CLIs on primo (Claude Code, Codex, Grok/Azoth) — dispatch with model+effort named explicitly (of record)
paths_read:
  - $HOME/.config/phlow/roles-wired.toml (machine: primo) — planner/coder/reviewer pins, read verbatim 2026-11-10
  - references/ESTATE-ROUTES.md and references/ATTEMPT-LOG.md in this bundle (machine: hatch)
paths_written:
  - $HOME/workspace/<task>/ (machine: hatch) — the attempt log, one per pinned task, shipped with the task's report
processes_services:
  - rose-serve.service (machine: primo) — rose local serving, 127.0.0.1:11434, POST /api/chat and /api/generate, GET /api/tags (of record)
  - Granite school llama-server (machine: primo) — 127.0.0.1:11435, POST /v1/chat/completions, GET /health (of record)
sibling_skills:
  - ai-mcp-mcp-skill-async-develop-phlow (SK-0010)
external_services:
  - none named as a direct API — cloud routes are the primo harness CLIs (Claude Code, Codex, Grok/Azoth), reached on primo, auth via those harnesses' own accounts

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, references/ESTATE-ROUTES.md, references/ATTEMPT-LOG.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-05)

provisioning:
  generated: 2026-12-20, skill-flakes tranche, from this map's binaries field
  rows:
    - binary: phlow
      provisioned_by: mcp-server
