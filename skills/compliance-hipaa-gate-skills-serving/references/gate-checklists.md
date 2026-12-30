# Gate checklists — HIPAA skills serving

Working reference for `compliance-hipaa-gate-skills-serving`. Source
of record: hatch `~/workspace/gunsmith-hipaa-20261220/DETERMINATION.md`
§§4–6 (2026-12-20). Where this file and the determination differ, the
determination governs. Classification values: STANDARDS.md §2.7;
artefact content rule: STANDARDS.md §2.6.

## Gate A — before a PHI-handling skill is authored or stored

- **A-1 Authoring rule in force.** No real PHI in any artefact file
  from the first draft; examples synthetic or de-identified to
  45 CFR 164.514. A skill found with real PHI is quarantined by move
  as a Configuration-A incident — never quietly edited clean.
- **A-2 Classification at intake.** Labelled `phi_handling: phi` at
  authoring/intake time. Unlabelled is presumed non-PHI; a mislabel
  is a gate failure, not a paperwork slip.
- **A-3 Segregated storage only.** The segregated corpus root from
  day one — drafts included, and sync copies and backups follow the
  same rule.
- **A-4 Scan before storage.** The PHI-content scan runs at intake,
  before the files land in the root.
- **A-5 No PHI in the surrounding machinery.** Eval prompts, fixtures,
  cards, benchmark inputs, registry notes — no PHI in any file the
  project generates about the skill.

## Gate S — before a PHI-handling skill is served

- **S-1 Classification & content.** Classification present; scan
  record shows no Safe Harbor identifier patterns in any file.
- **S-2 Segregated storage.** Segregated root, named filesystem
  permissions; not the general corpus.
- **S-3 Journal live.** Access journal recording list/get/read for the
  segregated root, tamper-evident, retention-named. Journal content is
  identifiers, timestamps, URIs, digests, outcome codes — never
  payloads or free-text parameters (a journal that captures content
  is Configuration C).
- **S-4 Authenticated, scoped access.** Every client authenticated by
  unique identity and PHI-scoped; unauthenticated and out-of-scope
  refusals **demonstrated**, not designed.
- **S-5 Deprovisioning.** A revocation path exists and has been
  exercised.
- **S-6 Risk analysis.** The serving surface, including this skill's
  class, is inside a current §164.308(a)(1) risk analysis with a
  management plan (run via `compliance-hipaa-run-risk-assessment`).
- **S-7 Incident readiness.** The serving-surface incident procedure
  names this configuration.
- **S-8 Arrangement (CE/BA flows only).** Executed BAA on file before
  the first fetch; hosting determination on file; consumer surface
  verified covered.

**Forms of the gate.** Local stdio serving to the operator's own
project consumers, procedure-only skills, no CE arrangement: S-1…S-7.
Remote serving: all of S-1…S-8 **plus** authenticated encrypted
transport (§164.312(e)) demonstrated on the live path. No
partial-pass state exists.

## Barred moves (determination §6) — refuse on sight

1. Serving a PHI-handling skill to a remote consumer before Gate S
   passes in full — including stdio-over-SSH tunnelling.
2. Serving a PHI-handling skill to *any* consumer, local included,
   before S-3/S-4.
3. Authoring with real patient examples "to clean later".
4. Storing PHI-handling skills in the general corpus "temporarily".
5. Any CE-facing use — demo, pilot, trial — before S-8.
6. Describing anything as "HIPAA-compliant gunsmith" — barred
   permanently.

## Hard limits behind the gates (determination §4(iii))

1. No real PHI inside any served artefact, ever.
2. No remote serving of PHI-handling skills before the journal,
   authenticated identity, scoped catalogues, and encrypted
   authenticated transport all exist **and are evidenced**.
3. No PHI workflow through a non-covered consumer surface (Claude
   Code; API MCP connector / MCP tunnels) under any BAA-based claim.
4. No service to or for a covered entity without an executed BAA
   where the operator is a BA for the flow; no arrangement in which
   PHI transits gunsmith at all until the gate has passed for that
   arrangement.
5. No CE ePHI workflow hosted on primo or any personal/uncontrolled
   infrastructure.
6. No compliance claim — no "HIPAA-compliant" / "HIPAA-certified"
   wording for gunsmith or any skill, card, or page.

## Control build order (determination §4(i)) — what S-items wait on

1. Access journal (PHI-free by construction, hash-chained).
2. Unique client identity + person/entity authentication.
3. Scoped catalogues over a segregated corpus root.
4. Authenticated encrypted transport — a condition of any listener.
5. Signed catalogue manifest (publisher authentication; production
   key waits on the project root ceremony).
6. PHI-content scan gate (the S-1 / A-4 mechanism).
7. Deprovisioning.

Phase gates: P-1 (segregated root + scan refusal demonstrated),
P-2 (journal/auth/scoping/deprovisioning demonstrated against the
running server), P-3 (BAA + hosting ruling + refreshed risk analysis
+ live remote refusal proof, per named arrangement).
