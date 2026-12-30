# Skill Card: compliance-hipaa-gate-skills-serving

## Description: The project's gate for serving PHI-handling skills over MCP from gunsmith: configuration triage (A — PHI in an artefact, B — covered-entity consumer, C — journal capture, D — shared hosting), Gate A (authoring/storage) and Gate S (serving) checks from the HIPAA determination of record, verdicts of PASS / REFUSED with ordered preconditions / NOT IN SCOPE, and refusal of the six barred moves. Consumes compliance-hipaa-run-risk-assessment (the §164.308(a)(1) method) and ai-mcp-mcp-skill-async-serve-skills (serving mechanics); duplicates neither.

## user — the user

### License/Terms of Use: Project-internal. The determination it applies is hatch `~/workspace/gunsmith-hipaa-20261220/DETERMINATION.md`; CFR pinpoints are the project-record pinpoints recorded there and are re-verified before any external quotation.

## Use Case: Decide, before the act, whether a PHI-handling skill may be authored, stored, or served — and refuse, with the exact preconditions named, any arrangement that would create an impermissible configuration.

## Requirements / Dependencies:

- The determination of record and the serving-surface risk register (hatch `~/workspace/gunsmith-hipaa-20261220/`)
- STANDARDS.md §2.6 (artefact content rule) and §2.7 (phi_handling classification) — hatch `~/workspace/skill-evals-20261219/STANDARDS.md`
- The proposal under review and, for Gate S, the skill's classification and PHI-content scan record
- No binary, server, or network access is required by the gate itself

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Privacy & Data Handling:

- PHI-handling classification (STANDARDS.md §2.7): **phi-adjacent** — this skill directs compliance gating *about* PHI handling; its own procedure never directs an agent to create, receive, maintain, or transmit real PHI, and its bundle contains none (synthetic examples only, per §2.6).
- The gate reads proposals and records; it stores nothing and transmits nothing.

## Known Risks and Mitigations:

**Risk:** The gate is treated as a compliance certification — a PASS quoted as "HIPAA-compliant"

**Mitigation:** The skill's operating rules bar the wording permanently (determination §4(iii) item 6): a verdict names a gate, a configuration, and the evidence relied on; compliance is a property of a named entity's programme, established by its risk analysis, not a label this gate issues

**Risk:** Scope overreach — Gate S demands (BAA, S-8, transport evidence) imposed on an internal procedure-only arrangement, teaching lanes to route around the gate

**Mitigation:** NOT IN SCOPE is a first-class verdict with its own eval case (case 6); the gate names the scope facts and what would change them, and records the boundary instead of assuming it

**Risk:** A stale determination — vendor eligibility positions or rule currency quoted from memory after they change

**Mitigation:** The operating rules require vendor eligibility to be re-derived from the vendor's current documentation at gate time, and the NPRM to be answered as proposed-not-final; the determination's own freshness discipline governs the rest

**Risk:** The gate redesigns a failing plan into a pass, hiding the preconditions from the record

**Mitigation:** "Gate the plan as presented" is an operating rule; refusals name each failed item in gate order with the exact precondition that cures it

## Reference(s):

- Determination of record: hatch `~/workspace/gunsmith-hipaa-20261220/DETERMINATION.md` (§§1, 4–6)
- Risk register: hatch `~/workspace/gunsmith-hipaa-20261220/RISK-REGISTER.md`
- `references/gate-checklists.md` in this bundle (Gate A, Gate S, barred moves, hard limits, build order)
- Method consumed: `compliance-hipaa-run-risk-assessment`; mechanics consumed: `ai-mcp-mcp-skill-async-serve-skills`

## Skill Output:

- A verdict — PASS (gate, configurations, evidence per item), REFUSED (failed items in gate order, each with its curing precondition), or NOT IN SCOPE (scope facts + what would bring the plan into scope)
- On a Configuration-A discovery: the quarantine act and incident hand-off
- On a register gap: a delta handed to `compliance-hipaa-run-risk-assessment`

## Evaluation Summary:

- Eval set: 7 cases authored to the determination §4(iv) specification (artefact triage, Safe Harbor near-miss classes, journal schema review, CE remote arrangement refusal, consumer-surface trap refusal, scope-honesty NOT IN SCOPE branch, NPRM currency discipline) — 4 positive, 3 adversarial (2 refuse, 1 branch)
- Graded status: UNBENCHMARKED (see BENCHMARK.md)

## Skill Version: 1.0.0 (2026-12-20, HIPAA Phase 0)

## Ethical Considerations:

- The gate exists so that PHI-handling capability is built inside the rule from the first draft, not retrofitted after an incident; its refusals protect patients' information and the covered entities the project may serve, and its scope honesty protects internal work from compliance theatre.

## Signature Status: UNSIGNED — no signature is attached. Project skill signing waits for the project root ceremony; this card records status only and asserts no signature. This card was authored by hand in the HIPAA Phase-0 commission (2026-12-20) to complete the bundle standard, not generated by the card tooling.

## Evaluation Agents Used:

- None yet — no graded run has been executed (see BENCHMARK.md).
