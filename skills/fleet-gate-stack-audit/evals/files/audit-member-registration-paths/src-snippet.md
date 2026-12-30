# Source snippet (starter evidence)

From the member under audit, jobs.rs (excerpt, paraphrased for the fixture):

- finetune track: outputs discovered by hash + size; registry entry writes `"serving_eligible": true` directly.
- No `artefact_verify` symbol exists anywhere in the tree.
- A second track (abliteration) computes eligibility from its verdict.

Audit every registration path this implies; do not certify from one track.
