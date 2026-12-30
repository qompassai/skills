# Touch map — compliance-hipaa-gate-skills-serving

Gate skills-over-MCP serving for PHI: Gate A / Gate S checks against
the HIPAA determination of record, configuration triage (A/B/C/D),
and refusal of the six barred moves. A decision skill: it reads
records and proposals and issues verdicts; it runs no server, stores
nothing, and changes no configuration.

## touches

- files_read:
  - the proposal under review — a skill bundle, draft, fixture set,
    storage placement, or serving arrangement, wherever the proposer
    staged it; read, never modified by the gate
  - the determination of record at
    `$HOME/workspace/gunsmith-hipaa-20261220/DETERMINATION.md`
    (hatch) — §§4–6 are the gate's law
  - the serving-surface risk register at
    `$HOME/workspace/gunsmith-hipaa-20261220/RISK-REGISTER.md`
    (hatch) — read for the Gate S-6 currency check
  - the gated skill's `SKILL.md` frontmatter (`phi_handling`,
    STANDARDS.md §2.7) and its PHI-content scan record, where the
    scan exists
  - the project skill standard at
    `$HOME/workspace/skill-evals-20261219/STANDARDS.md` — §2.6
    (artefact content rule) and §2.7 (classification)
- files_written:
  - none inherent — the verdict is conversational; a written gate
    record is filed only at the proposer's or the lane's request, at
    that request's own path (the HIPAA tree for determination-class
    acts)
- mcp_tools:
  - none called by the gate itself; the gate *rules on* gunsmith's
    SEP-2640 serving surface (`skills/list`, `skills/get`,
    `resources/read`) as operated under
    `ai-mcp-mcp-skill-async-serve-skills`
- project_skills_consumed:
  - `compliance-hipaa-run-risk-assessment` — the §164.308(a)(1)
    SP 800-30 method; Gate S-6 checks its output's currency, and
    register deltas are handed to it
  - `ai-mcp-mcp-skill-async-serve-skills` — the serving mechanics the
    gated arrangements use
- external_services:
  - none inherent — vendor HIPAA-eligibility positions (the
    consumer-surface check) are re-derived from the vendor's current
    published documentation at gate time when a plan depends on them;
    no fixed product or URL is named in the bundle
- binaries:
  - none
- paths:
  - variable form only (`$HOME/workspace/...` on hatch); the gate
    names primo paths (the corpus root, `/opt/gunsmith`) only as
    facts inside verdicts, never as its own working paths

## portability

- class: P (portable as written) — the method is host-independent
  text work over records; the project-specific anchors are the
  determination, the register, and STANDARDS.md, all named as
  documents of record rather than machinery.
