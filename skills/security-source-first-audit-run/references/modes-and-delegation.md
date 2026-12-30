# Modes and delegation

Distilled from the upstream skill's SKILL.md, DIFF-REVIEW.md,
UNIT-REVIEW.md, DELEGATION.md, and HUNTING.md
(cloudflare/security-audit-skill @ ff8913ca, MIT), rprojectd under
project lane discipline.

## Guidance mode

Default on load. Answers come from the class material: threat
modelling, the attack-class catalog (web/protocol/auth, client-side,
cloud and deployment, data isolation and lifecycle, memory safety,
resource exhaustion, supply chain, AI/LLM surfaces, desktop/mobile
IPC), and framework defaults. Loading the skill in this mode
authorises no audit, no file creation, and no target access beyond
what the user hands over in the conversation.

## Diff review

- Packet = the diff, the base versions of changed files, and the
  threat model from the base — built through the neutralised git
  invocation (see SKILL.md, hostile-repo hygiene).
- One read-only reviewer lane per change. The reviewer gets the model
  credential and nothing else: no deploy keys, no registry tokens, no
  write token for the repository.
- Output is gated: findings validated against the finding standard,
  then a pass/fail verdict under the run's stated policy (fail-on
  threshold, confidence floor, scope). Reviewer text is escaped
  before it enters any report or comment surface — reviewer output is
  data too.

## Unit review

- Plan: divide the checkout into units of ~12 files, grouped so a
  unit is reviewable in one pass. Files that cannot be read (LFS
  pointers, sparse-checkout absences) enter the ledger as gaps at
  plan time, not as surprises at report time.
- Packets: each unit's packet carries the unit's files, the matching
  attack-class material selected by signal, and the relevant
  framework defaults — bounded in size, selected mechanically, the
  selection recorded.
- Review: one read-only reviewer lane per unit, spawned under the
  environment allowlist. Replies are saved byte-exact; the merge
  never paraphrases a finding into existence.
- Merge and second check: findings merged and deduplicated by defect;
  a second-check pass re-reads each surviving finding's evidence.
- Cross-unit passes, as triggered: cross-unit data flow, lifecycle
  and entry points, variant analysis (the same defect in sibling
  code), history (was this boundary crossed before), chain analysis
  (findings that compose), advisory reachability, dependency-source
  and dependency-parser review (the last two behind the egress
  approval in SKILL.md).

## Full audit (six-phase)

Recon (census, threat model, attack surface) → hunting waves led by
the coverage ledger → candidate validation against the finding
standard → structured output validated against a schema → independent
verification of the record → target-neutral report. Each phase's
output is an artefact the next phase consumes; no phase trusts an
unwritten intermediate.

## Delegation rules (all modes)

- Reviewers are read-only and write-isolated; the coordinator is the
  only writer, and writes only report artefacts outside the target.
- A canary/self-test precedes a delegated run: the harness must prove
  it can spawn, bound, time out, and reap a reviewer before real
  packets are issued.
- Timeouts kill the whole process group, not the leader alone.
- One user approval covers exactly the lanes named in it (count,
  mode, target). Additional waves need their own approval.
