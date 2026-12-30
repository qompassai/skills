# Touch map — decision-fresh-verdict-run

Fresh-verdict procedure: it frames exactly one decision in a neutral, evidence-only brief and dispatches it to a genuinely fresh agent session for an independent verdict, then returns that verdict unsteered. Its only touch beyond the conversation is the fresh session it spawns and the record it leaves.

mcp_servers:
  - none (no MCP server is used)
mcp_tools:
  - none (no MCP tools are used)
binaries:
  - none (no binary is invoked)
paths_read:
  - the evidence the brief is built from — sources named per brief; no fixed path in the bundle
  - references/verdict-and-brief.md in this bundle (machine: hatch)
paths_written:
  - the neutral brief and the returned verdict, recorded with the prior-verdicts record the procedure maintains (Rule 13) — destination is the commissioning record, no fixed path in the bundle
processes_services:
  - a fresh agent session, spawned for the verdict and ended with it — no standing process or port
sibling_skills:
  - none (no sibling skill is named in the bundle)
external_services:
  - none (no external service is called)

provenance:
  generated_from: author knowledge + bundle text (+ live probe where done)
  sources: SKILL.md, skill-card.md, references/verdict-and-brief.md, references/upstream-provenance.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-01)
