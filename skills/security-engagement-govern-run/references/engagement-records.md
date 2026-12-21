# Engagement records — project forms

The eleven upstream document templates (superagent-ai/skills @
cec5c9d9, MIT), re-cast as project engagement records. Upstream's
template set covered: engagement plan, rules of engagement,
authorization letter checklist, recon log, findings register,
evidence index, exploitation validation note, post-exploitation
note, remediation tracker, executive summary, and final report. The
project forms keep that coverage with the fields below; a record is
opened at engagement start and closed with the final report.

## Engagement record — required fields

- **Identity:** engagement id, target (named exactly), owner of the
  target, engagement lead, window (start/end).
- **Authorization:** the evidence class satisfied (signed agreement /
  owner letter / bounty scope / own system with ownership stated)
  and where the evidence itself is held. *No active step is recorded
  before this field is complete.*
- **Scope:** in-scope systems and techniques; out-of-scope named
  explicitly; `unsafe_to_test` classifications with reasons.
- **RoE:** named post-exploitation techniques authorized (or "none");
  proof-depth rule (canary data only for exfiltration tests);
  stop conditions and the contact who can halt the engagement.
- **Log:** recon observations, hypotheses (labelled), validations,
  findings — each with timestamp, source, and evidence pointer.
- **Findings:** severity from demonstrated impact, reproduction,
  remediation at cause; negative results recorded as negative.
- **Excursions:** any scope excursion, including accidental, with
  its disposition.
- **Close:** final report pointer; evidence held under evidence-hold
  discipline with its disposition named (retained / returned /
  destroyed per the agreement).

## Reporting forms

- **Executive summary:** scope, authorization basis, findings by
  severity with demonstrated impact, the one-paragraph honest state
  (what was not tested and why).
- **Final report:** the full findings register with evidence and
  reproduction, the remediation tracker, and the residual line —
  surfaces in scope that were not reached, techniques authorized but
  not run, hypotheses left unvalidated.
