---
name: compliance-overlays-apply
description: >-
  Work the overlays above HIPAA for a Washington healthcare
  nonprofit: the WA My Health My Data Act (where it applies
  despite HIPAA — the carve-out is data-level, not entity-level),
  HUD HMIS privacy/security standards and the applicability
  determination for a grant-tracking application, and the
  grant-compliance register (funder terms, retention
  reconciliation, single-audit readiness). Use when scoping a
  data-mapping exercise, answering an HMIS applicability
  question, or building the grant register. Companion to
  bacchetta curriculum Module 09.
compatibility: Requires the organisation's grant awards and funder terms, the CoC policies where HMIS may apply, and counsel for the legal determinations this skill frames but does not make.
metadata:
  origin_lane: qompassai
  domain: research-and-evaluation
  content_label: sensitive-data
  phi_handling: phi-adjacent
---

# Washington & Sector Overlays — Module 09

## Purpose

HIPAA is the floor, not the ceiling. Three overlays matter here:
a state health-privacy law with a private right of action, the
federal homeless-services data regime that may govern the grant
application, and grant-compliance machinery that can claw back
funding. This skill produces the inventories and determinations
counsel and funders will ask for. Artefacts:
`templates/grant-register.md` and the retention reconciliation
inside it.

## 9.1 WA My Health My Data Act (RCW 19.373)

- MHMDA (effective 2024) covers the health data HIPAA doesn't:
  "consumer health data" held outside HIPAA's covered-entity
  perimeter. **Nonprofits are expressly regulated entities; there
  is no size or revenue threshold.**
- **The HIPAA carve-out is data-level, not entity-level:** data
  that *is* PHI is exempt; a covered entity's *non-PHI* consumer
  health data is still regulated. Exposure lives at the edges:
  website/app analytics touching health-service pages, marketing
  and outreach lists, donor/volunteer data with health context,
  wellness/programme data not treated as PHI, and client data in
  systems outside the HIPAA perimeter (the grant app is the
  candidate to analyse).
- Obligations: a separate, prominently linked **consumer health
  privacy policy**; consent before collecting/sharing beyond
  what's needed for a requested service; a signed, specific
  authorization before any *sale*; consumer rights to confirm,
  access, and **delete**; a ban on geofencing around healthcare
  facilities; proportionate security practices. Enforcement via
  the Consumer Protection Act — AG **and a private right of
  action**, which makes this a litigation risk, not paperwork.
- Your work: run the data-mapping exercise (which systems hold
  WA consumer health data that is *not* PHI?), hand counsel the
  inventory that makes the applicability memo possible (the memo
  itself is a legal determination), and fold deletion/consent
  handling into the same request playbook staff use for HIPAA
  access requests — one playbook, not two.

## 9.2 HUD HMIS and the grant-tracking application

Settle applicability **with evidence, in writing**, before the
application's security review (Module 04):

1. Identify the funder(s). If homeless-services money is HUD /
  Continuum of Care money, the app may *be* the HMIS, *feed* the
  HMIS, or be purely internal — three different answers.
2. If HMIS applies: HUD's Data Standards define the universal
   data elements and data-quality expectations (completeness and
   timeliness are monitored and affect funding); the privacy/
   security standards require a posted privacy notice, defined
   uses/disclosures of protected personal information, client
   consent norms, unique user IDs, access control, and
   workstation/network safeguards. **The local CoC's own HMIS
   policies are the operative document** — obtain them, and
   identify the CoC's HMIS lead/administrator as a standing
   operational dependency.
3. Add the applicable standards to the Module 04 review checklist
   (unique IDs, role-based access, audit trails, privacy-notice
   alignment).
4. **Domestic-violence carve-out:** victim service providers are
   prohibited from entering personally identifying information
   into HMIS and use a comparable database instead. If any
   programme serves DV survivors, verify its data never transits
   the grant-app/HMIS path.

## 9.3 Grant-compliance touchpoints

- **Funder terms rule:** each award's agreement carries its own
  data, reporting, and retention clauses; the strictest
  applicable term wins. The grant register records, per award:
  funder → programme → data terms → retention → reporting
  cadence → owner.
- Federal awards bring Uniform Guidance (2 CFR 200)
  expectations — internal controls over compliance, and a
  **single audit** past the current federal-expenditure
  threshold (verify the threshold and the organisation's status
  with finance).
- **Retention conflicts resolve to the longest period:** HIPAA
  documentation 6 years; grant records commonly 3+ years after
  the final report; HMIS/CoC its own schedule. The document
  policy takes the longest applicable period per record class;
  legal holds override all schedules.
- **Flow-down:** where grant money flows onward (e.g. payments
  issued on clients' behalf), the data and audit terms flow with
  it — Module 07's dual-control and reconciliation controls are
  also grant-compliance controls.

## Gates

- The HMIS applicability question has a written answer with its
  evidence; the CoC policies are on file if it applies.
- The MHMDA inventory exists and counsel's memo is commissioned;
  the consumer health privacy policy's status (exists? separate?
  linked?) is a known fact, not an assumption.
- DV-programme data separation is verified, not presumed.
- Every award is in the grant register with retention
  reconciled to the longest applicable period.

## Guardrails

- Preconditions: each overlay's applicability question is answered in writing with its evidence before any inventory or register work rests on it — HIPAA is the floor, not the ceiling.
- Forbidden: treating the MHMDA carve-out as entity-level when it is data-level; presuming DV-programme data separation instead of verifying it; reconciling retention to anything shorter than the longest applicable period.
- Stop conditions: an applicability question cannot be answered from the evidence in hand, or a funder term conflicts with a retention rule — stop that overlay and name the conflict for counsel rather than choosing by assumption.
- Owner-escalation acts: the legal determinations (HMIS applicability, MHMDA scope, counsel's memo) and any funder negotiation are counsel's and leadership's acts; this skill builds the inventories and frames the questions.

## Outputs

- Artefacts: the overlay artefacts of record — the MHMDA inventory and privacy-policy status, the HMIS applicability determination with its evidence, and the grant register with retention reconciled per award.
- Homes: the evidence tree the audit calendar names; the grant register in templates/grant-register.md in this skill.
- Formats: determinations in writing with their evidence cited, register rows per award with funder, terms and retention period named.
- Verification: every award is in the register, retention reconciles to the longest applicable period, and each determination traces to its named evidence.
- Failure output: the overlay whose applicability stayed undetermined named as open with the missing evidence stated — never treated as not applicable by default.
