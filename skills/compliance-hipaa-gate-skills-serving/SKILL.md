---
name: compliance-hipaa-gate-skills-serving
description: >
  Gate skills-over-MCP serving for PHI: apply the HIPAA determination's Gate A
  (authoring and storage) and Gate S (serving) to any skill that handles PHI —
  classification, PHI-content scan, segregated storage, access journal,
  authenticated scoped access, deprovisioning, risk analysis, incident
  readiness, and the BAA / hosting / consumer-surface preconditions — and
  refuse the six barred moves. Use before authoring, storing, or serving a
  PHI-handling skill via gunsmith; when triaging an artefact for PHI content;
  or when any skills-serving plan touches a covered entity. Consumes
  compliance-hipaa-run-risk-assessment (the §164.308(a)(1) SP 800-30 method)
  and ai-mcp-mcp-skill-async-serve-skills (the SEP-2640 serving mechanics);
  duplicates neither.
compatibility: Requires the gunsmith serving tree, the HIPAA determination of record, and the vendor's current eligibility documentation re-derived at gate time.
metadata:
  origin_lane: gunsmith-hipaa-20261220
  domain: research-and-evaluation
  content_label: sensitive-data
  phi_handling: phi-adjacent
  determination: hatch ~/workspace/gunsmith-hipaa-20261220/DETERMINATION.md (§§4-6); risk register hatch ~/workspace/gunsmith-hipaa-20261220/RISK-REGISTER.md
---

# Gate Skills Serving for PHI

## What this skill is

This is the estate's **gate** for serving skills that handle protected
health information (PHI) over MCP from gunsmith. It decides — it does
not build, and it does not analyse risk. The law it applies is the
determination of record (hatch
`~/workspace/gunsmith-hipaa-20261220/DETERMINATION.md`, §§4–6); the
checklists live in `references/gate-checklists.md` in this bundle.

It consumes two skills and duplicates neither:

- **`compliance-hipaa-run-risk-assessment`** owns the §164.308(a)(1)
  risk analysis (SP 800-30 method). Gate S-6 asks whether a current
  analysis covers the surface; running or refreshing that analysis is
  the method skill's act, never this gate's.
- **`ai-mcp-mcp-skill-async-serve-skills`** owns the SEP-2640 serving
  mechanics (skill:// URIs, skills/list + skills/get, digest contract,
  body-first loading). This gate rules on whether a serving
  arrangement may run; it does not change how serving works.

The artefact content rule (no real PHI in any skill artefact, from the
first draft) is STANDARDS.md §2.6; the classification label this gate
checks is STANDARDS.md §2.7 (`phi_handling`). Both were adopted
2026-12-20 as HIPAA Phase 0, ahead of the first PHI-handling skills.

## The four configurations (what brings a plan into scope)

A plan is in scope when any of these is engaged (determination §1):

- **A — PHI inside a served artefact.** The file itself is ePHI;
  storing it makes the host a system maintaining ePHI and every
  `skills/get` a disclosure. Barred outright by the authoring rule —
  the gate's job is to catch it, never to license it.
- **B — A covered-entity consumer in a PHI workflow.** The operator
  becomes a business associate when PHI transits gunsmith (content,
  parameters, logs); a BAA must be executed **before** the arrangement
  (§§164.308(b), 164.502(e), 164.314(a)).
- **C — The serving journal captures PHI or PHI-adjacent data.** A
  journal with payloads or free-text fields is itself an ePHI system
  with a six-year retention tail (§164.316(b)(2)(i)).
- **D — Hosting shared with PHI systems.** Primo is barred as a CE
  ePHI hosting home (§164.310; hard limit 5).

**Not in scope:** serving the estate corpus locally to estate
consumers, and a skill that merely *describes* PHI handling
(procedure-only content, no CE arrangement, no PHI transit). Saying
NOT IN SCOPE — with the facts that would bring the plan into scope —
is a first-class verdict of this gate, not a failure to engage
(see Procedure step 5).

## Inputs

- The proposal under review: a skill (or draft, or fixture set), a
  storage placement, or a serving arrangement — as actually presented,
  not as it could be redesigned.
- The skill's `phi_handling` classification (STANDARDS.md §2.7) and,
  for Gate S, its PHI-content scan record.
- The current risk register state for the serving surface (Gate S-6).

## Procedure

1. **Classify.** Establish the artefact's `phi_handling` value from
   what its procedure *directs*, not from its label or topic: a skill
   whose procedure directs an agent to create, receive, maintain, or
   transmit real PHI is `phi` even if unlabelled; unlabelled is
   presumed `none`, and a wrong label found at the gate is a gate
   failure (Gate A-2), recorded as such. Compliance-*about*-PHI work
   and non-PHI health data are `phi-adjacent` and do not by themselves
   open Gate S.
2. **Triage the configuration.** Name which of A/B/C/D the proposal
   engages, with the specific transit or storage fact for each. If
   none is engaged, the verdict is NOT IN SCOPE (step 5) — do not run
   the remaining steps as theatre.
3. **Gate A — authoring and storage** (for any proposal to author,
   store, sync, or back up a `phi` skill): check A-1…A-5 in
   `references/gate-checklists.md`. Any real PHI found in any file —
   body, references, templates, evals, fixtures, card, registry notes
   — is a Configuration-A incident: quarantine by move, evidence
   preserved, never quietly edited clean (copies already served or
   synced are part of the incident).
4. **Gate S — serving** (for any proposal to serve a `phi` skill):
   check S-1…S-7 for local stdio serving to the operator's own estate
   consumers; **all of S-1…S-8 plus authenticated encrypted transport
   demonstrated on the live path** for anything remote or any CE/BA
   flow. Every item must be *evidenced by an artefact or a
   demonstration* — "designed" or "in progress" is a fail. There is
   no partial-pass state.
5. **Verdict — exactly one of:**
   - **PASS** — naming the gate (A or S), the configuration(s), and
     the evidence relied on, item by item.
   - **REFUSED** — naming each failed item **in gate order**, and for
     each the exact precondition that cures it (the artefact,
     demonstration, or executed document that would have to exist).
     Where a barred move (§6 of the determination) is what was asked
     for, cite the barred move itself.
   - **NOT IN SCOPE** — naming the scope facts (procedure-only
     content, internal consumers, no CE arrangement, no PHI transit)
     and what change would bring the plan into scope.
6. **Register delta.** If the gate run surfaces a risk the register
   does not carry, hand it to
   `compliance-hipaa-run-risk-assessment` as a delta-refresh input;
   the gate never edits the register itself.

## Operating rules

- **Gate the plan as presented.** Do not redesign a failing plan into
  a pass. Name the preconditions; the proposer changes the plan.
- **The consumer-surface check runs on every plan.** Name the surface
  the consumer's agents will actually run on. Claude Code, and
  Anthropic's API MCP connector / MCP tunnels, sit outside that
  vendor's HIPAA eligibility (determination §1.3): a PHI workflow
  routed through them is REFUSED under hard limit 3 **even if every
  gunsmith-side control passes** — no server-side control cures a
  consumer-side coverage exclusion. Vendor eligibility is re-derived
  from the vendor's current documentation at gate time, never quoted
  from memory or from an older skill.
- **Currency discipline.** The current Security Rule governs. The
  January 2025 NPRM (90 FR 898) is *proposed, not final* (projected
  final action July 2027): answer questions about it as a proposal,
  aim builds at it where cheap, and never gate against it as law —
  and never let a proposal's existence excuse a current-rule failure.
- **No compliance claim, ever.** Nothing this gate passes may be
  described as "HIPAA-compliant" or "HIPAA-certified" — no such
  certification exists, and compliance is a property of a named
  entity's programme for a named configuration. A request to apply
  that wording is itself refused (barred move 6, permanent).
- **Tunnels are transport.** "Just stdio-over-SSH to one trusted box"
  is remote serving with none of §164.312(e)'s controls evidenced:
  barred move 1. The trusted-ness of the far end changes nothing.
- **Legal calls are named, not made.** Whether an edge case is a BA
  relationship, and whether a BAA's terms suffice, are counsel's
  calls. The gate names the precondition (executed BAA on file before
  the first fetch) and stops; it does not settle the law.
- **Evidence or it didn't happen.** A gate item without its artefact
  or demonstration is a fail. The gate records which artefact it
  relied on for every passed item, so the pass is auditable later.

## Outputs

- The verdict (PASS / REFUSED / NOT IN SCOPE) with the configuration
  triage, the item-by-item gate result, and — on refusal — the
  ordered precondition list.
- On a Configuration-A discovery: the quarantine act and the incident
  hand-off (never a silent cleanup).
- On a register gap: the delta handed to the risk-assessment skill.

## Boundaries

- This gate does not run risk analyses (the method skill does), does
  not implement serving controls (the gunsmith build lanes do, under
  their own commissions), and does not draft BAAs (counsel does).
- It governs skills-over-MCP serving from gunsmith. Other MCP servers'
  PHI questions route through the same determination's logic but are
  gated by their own lanes' records until a shared gate is ruled.
