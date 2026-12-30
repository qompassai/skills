# Touch map — domain-modeling

Builds and sharpens a project's domain model in the working repo: challenging terms against the glossary, sharpening fuzzy language, and writing GLOSSARY.md and ADR files inline the moment a term or decision resolves. It touches only files in the repo being worked in.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - none — no binary is invoked; the work is reading code and editing markdown in the working repo
paths_read:
  - GLOSSARY.md / GLOSSARY-MAP.md and docs/adr/ in the working repo, plus the code being cross-referenced (machine: hatch or primo — whichever hosts the repo)
paths_written:
  - GLOSSARY.md (repo root, or per-context under src/<context>/) in the working repo — created lazily when the first term resolves
  - docs/adr/<NNNN>-<slug>.md in the working repo — created lazily when the first ADR is needed
processes_services:
  - none — no process or service
sibling_skills:
  - grill-with-docs (SK-0603) — this skill is its docs delegate (per the project intake notes); grilling (SK-0608) is the interview half
external_services:
  - none — no external service is contacted

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill-card.md, ADR-FORMAT.md, GLOSSARY-FORMAT.md, references/project-intake-notes.md
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-04)
