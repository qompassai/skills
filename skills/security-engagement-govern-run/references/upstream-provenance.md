# Upstream provenance

- **Source:** github.com/superagent-ai/skills, path `skills/hacker/`,
  commit `cec5c9d99a86ae81041a89eee60f72ecb4d9cb1e`.
- **Licence:** MIT (repo-root LICENSE, © 2026 Superagent). The
  licence text is carried in this bundle as `LICENSE`. This bundle
  is a modified work; changes are listed below.
- **Review of record:** hatch
  `~/workspace/skill-batch4-20261219/REVIEW-hacker.md` (verdict
  ADAPT); staging copy with SHA-256 inventory in
  `~/workspace/skill-batch4-20261219/sources/hacker/FETCH.md`.
- **Build precondition discharged:** at review time only 2 of the 7
  playbooks had been read. Before this build, all 7 playbooks and
  all 11 templates in the staged tree were read in full by the
  building lane (2026-12-19). The content is consistently
  authorization-gated — written authorization / proof of ownership
  required, planning-only without it, `unsafe_to_test` taxonomy and
  unsafe-by-default lists in every playbook and template. Nothing
  found contradicts the review; the adaptation proceeds on the
  review's terms.

## Kept

The authorization gate at full strength, the engagement loop
(recon → analysis → validation at proof depth → RoE-named
post-exploitation → reporting), the `unsafe_to_test` taxonomy and
unsafe-by-default lists, and the eleven-document coverage.

## Project changes

1. **External `agent-browser` dependency dropped.** Browser work
   routes through the project browser route under the engagement
   record; no unvetted external automation tool is load-bearing.
2. **Templates re-cast** as project engagement records
   (references/engagement-records.md) with the authorization field
   as a hard precondition for recording any active step.
3. **SKILL.md trimmed against its references** per the review — the
   upstream body duplicated playbook content inline; the project body
   carries the gate, the loop and the routing, and points at the
   references for the rest.
4. **Composition named:** Decepticon's own skill and written-
   authorization discipline, and the project evidence-hold rule;
   where gates overlap, the stricter governs.
