# Skill Card: fleet-primo-heavy-broker-operate

## Description: Operate and diagnose the primo heavy broker — the FIFO class-lock admission broker for primo heavy compute: register-once idempotent-by-job-id queueing, sequence-number order, strict head-of-line FIFO, the 12 GiB RAM floor, global one-job serialization, stale-waiter lease reaping, the hash-chained queue journal and the other records of record (queue store, contention log, run summaries) plus C-6 ALERTS.md, status as the one-command picture, the named refusal reasons and exit-code contract, and the failure diagnosis playbook. Use when submitting, waiting on, or stuck behind brokered heavy work on primo, or when a brokered job starves, is refused, or vanishes. Trigger keywords: heavy broker, primo-heavy-broker, run_brokered, FIFO queue, queue-status, brokered job refused, exit 3, queue-wait, queue-reap, contention log, ALERTS.md, broker starvation.

This skill is ready for use within the user's project. Its grade is PROVISIONAL (calibration loop pending, project-wide).

## user — the user

### License/Terms of Use: Project-authored; no licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination).

## Use Case: Submit heavy work to primo correctly (one logical job = one job-id, honest declared peaks, the canonical wrapper), read the broker's state and records to answer who is running / who is waiting / why a job was refused, and diagnose broker failures from the broker's own records using the playbook — including the killed-wrapper, duplicate-id, torn-state, full-disk, split-admission, and reboot cases.

## Requirements / Dependencies:

- The broker of record on primo: ~/.local/share/pax/heavy-broker/ (primo-heavy-broker.sh FIFO amendment 2026-12-21, run_brokered.sh, primo-heavy-contention-alerts.sh, broker-smoke.sh, README.md)
- Broker law: hatch ~/AGENTS.md, "Primo heavy-compute class locks"; FIFO implementation record: RECORD.md in the broker home (copy at hatch ~/workspace/broker-fifo-20261221/)
- Access route: ~/workspace/bin/primo-ssh (hatch) for reads and submissions
- references/queue-discipline.md, references/journal-and-records.md and references/diagnosis-playbook.md in this skill
- scripts/: none

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** An operator hand-edits queue files, holder records, or locks to "unstick" the broker, destroying the evidence and possibly double-admitting work

**Mitigation:** The skill's standing rule: state expires by rule (lease + token reaping, logged); diagnosis works from the records and the process table; the only sanctioned manual removals are named, and any last-resort removal is recorded with the file's contents first

**Risk:** A lane starves its own job by relaunching under fresh job-ids (the NeDO pattern) and blames the broker

**Mitigation:** The idempotence contract and the deterministic derived job-id are stated up front; playbook entry 3/8 makes the queue files of the dead generations the first read

**Risk:** The skill's description of broker behaviour drifts from the scripts as built

**Mitigation:** Every load-bearing claim was grilled against the live scripts on primo at authoring time (grill record: hatch ~/workspace/broker-fifo-verification-20261221/GRILL.md); the queue-discipline reference names the script as governing on any disagreement, and the P-Stack verification bundle for the broker re-proves the core journeys

## Reference(s):

- [references/queue-discipline.md](references/queue-discipline.md)
- [references/journal-and-records.md](references/journal-and-records.md)
- [references/diagnosis-playbook.md](references/diagnosis-playbook.md)

## Skill Output:

**Output Type(s):** Correct broker submissions (canonical wrapper invocations with stable job-ids and declared peaks), state readings (queue-status, holders, contention log, summaries), diagnoses with named causes and cures from the playbook, and — for broker changes — smoke + battery re-proof obligations

**Output Format:** Shell invocations on primo via primo-ssh; key=value record citations from the broker's own logs; markdown diagnosis notes in lane records

## Evaluation Summary:

Authored eval set: 4 evals (3 positive, 1 adversarial) in evals/evals.json — not yet run through the project runner; no benchmark verdict is claimed. The skill's claims were adversarially grilled against the broker scripts as built on primo at authoring time (v1), then re-grilled and cured against the v2 addendum build the same day, with findings and dispositions in the grill record (hatch ~/workspace/broker-fifo-verification-20261221/GRILL.md, v2 addendum section). A P-Stack verification process for the broker itself (per-target verification skill, control-broker helper, feature map, and one executed evidence bundle) lives in the same seat.

## Skill Version: sha256:a3ab9703ed54 (content hash of SKILL.md; supersedes sha256:c83d89fc3d19, the v1-broker text — the skill was re-grilled and cured against the v2 addendum build on 2026-12-21, see the grill record's v2 addendum)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

- Author: Pax lane (broker-fifo-verification, 2026-12-21), under user commissions 2026-12-21 07:53 / 08:02 / 08:03 PT
- Grill: same lane, adversarial pass against the live broker scripts (see GRILL.md in the seat)
