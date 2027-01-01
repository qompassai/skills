---
name: compliance-scoping-determine
description: >-
  Work out which laws and standards apply to a product or service before
  doing any of them: GDPR, CCPA, the EU Cyber Resilience and AI Acts, NIS2,
  PCI DSS, SOC 2, ISO 27001 and 42001, NIST CSF and 800-171, CMMC, FedRAMP.
  Ships a dated question list with official sources and a checker for the
  answers. Use when a customer asks "are you compliant", when entering a
  market, or when planning an audit. Not for doing the HIPAA analysis
  (compliance-hipaa-run-risk-assessment), state health and sector laws
  (compliance-overlays-apply), audit dates (compliance-calendar-run) or testing an
  app's security (security-asvs-commission-review).
license: Apache-2.0
compatibility: Requires the official source pages for each candidate regime, opened at scoping time — the bundled instrument list holds dated starting points, not the law.
metadata:
  author: Qompass AI
  category: security-crypto
  domain: research-and-evaluation
  phi_handling: phi-adjacent
---

# Compliance Scoping

Most compliance effort is wasted on rules that never applied, or on the right
rule in last year's version. Answer "does it apply, and why?" first. This is
preparation for a lawyer or auditor. It is not legal advice.

## Scope it

1. **Say what is in scope** in one sentence: which company, which product, whose
   data, sold where.
2. **Copy `templates/scope.json`** and answer every question in
   `references/instruments.json` with `applies`, `does-not-apply` or `unknown`.
3. **Open the official page** for each one that is not plainly outside, today.
   The list holds dated starting points. It is not the law.
4. **Write the deciding fact**, an owner and a next step. `unknown` with a named
   next step is a good answer. A guess is not.
5. **Check the record:**

   ```
   python3 scripts/check_scope.py scope.json
   ```

The checker wants all questions answered, a source on the official site, and a
check within 90 days. It refuses the words "we are compliant". No record shows that.

## Keep three kinds apart

| Kind | Examples | Who says yes |
|---|---|---|
| Law | GDPR, CCPA, Cyber Resilience Act, AI Act, NIS2 | Regulators and courts |
| Contract | PCI DSS, CMMC, NIST SP 800-171, FedRAMP | The customer, the card company or the agency |
| Voluntary | SOC 2, ISO 27001, ISO 42001, NIST CSF | An independent auditor, if you want proof |

One does not stand in for another. An ISO certificate does not answer GDPR. A SOC 2
report is an accountant's opinion, not a certificate. There is no "NIST certified".

## Dates that old pages get wrong

Checked on 2026-12-17. Check again.

- **EU AI Act:** stand-alone high-risk rules moved to 2 December 2027, and to
  2 August 2028 inside products. Most transparency duties did not move.
- **EU Cyber Resilience Act:** reporting has applied since 11 September 2026,
  also to products already sold: 24 hours, 72 hours, then a final report.
- **CMMC:** Phase 2 was due on 10 November 2026 and was suspended on 13 July 2026.
  Self-assessments and the DFARS clause still bind.

## Then do the work once

Controls overlap: who has access, what is logged, how a breach is handled. Keep one
control with one piece of evidence, and link each rule to it. Evidence is dated,
comes from the system itself, and shows the whole period an auditor asks about.

Stop and bring in a lawyer when two countries' rules conflict, when a regulator
writes to you, or when the clock on a breach has started.

## Validation note

`python3 tests/test_check_scope.py` covers 7 ordinary cases, such as an
honest unknown and a source that has aged out, and 9 bad ones, such as a
blog quoted as the law, an official name placed in front of another site,
and a claim of compliance.

## Provenance

Clean-room adaptation, written 2026-12-17 for Pax's instruction set 7. The
compliance router and its specialist skills in one collection were read
for which questions decide scope and which official pages answer them. No
source text, code or file was copied, and no source code was run.

- https://github.com/magnus919/agent-skills (MIT, copyright Magnus
  Hedemark, read at commit 61f5575)

Each source skill was audited first with the skill-content audit: CLEAN,
every file used was read. Lane record: `references/CENSUS.md`. Where the
estate's rules differ from the sources, the estate's rules win:

- Every answer needs an official source checked within 90 days, and a
  claim of compliance is refused.
- The CMMC date was corrected: the source predates the suspension of Phase
  2.
- HIPAA and state health law point to the estate skills that already cover
  them.

## Guardrails

- Preconditions: the scope is stated in one sentence first — which company, which product, whose data, sold where — and every instrument is answered applies, does-not-apply or unknown before any regime's work begins.
- Forbidden: presenting this scoping as legal advice — it is preparation for a lawyer or auditor; treating a dated starting point as the current law without opening the official page today; answering does-not-apply for an instrument whose deciding fact was never established.
- Stop conditions: a deciding fact cannot be established, or official sources disagree — the instrument stays unknown with a named owner and next step, never resolved by preference.
- Owner-escalation acts: the legal determination itself, and any decision to enter a market or commission an audit on this scoping, are the Owner's and counsel's acts; this skill scopes and hands over.

## Outputs

- Artefacts: the scoping of record — the dated question list with an answer and deciding fact per instrument, the official sources as opened, and the completed scope file from templates/scope.json checked by scripts/check_scope.py.
- Homes: the calling task's record home; the scope file travels with the product or service it scopes.
- Formats: structured scope JSON validated by the bundled checker, answers in the three-value form with owner and next step per row.
- Verification: the checker passes on the scope file, and every applies or unknown row carries its deciding fact, owner and next step; sources are dated as opened.
- Failure output: the instruments left unknown listed as unknown with their blockers — never a clean scope claimed over unanswered rows.
