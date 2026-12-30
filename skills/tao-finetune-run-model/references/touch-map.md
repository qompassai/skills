# Touch map — tao-finetune-run-model

Fine-tunes a Hugging Face model on primo with project discipline: research the model's current recommended route first, pass a 1-step smoke gate, recover with minimal changes, and emit an exact rerun script. Checkpoints stay local; Hub publishing is a separate authorised act, never a script default, and the source's NGC-container route is not carried over.

mcp_servers:
  - none
mcp_tools:
  - none
binaries:
  - none
paths_read:
  - the model's current documentation / model card and the library's current recommended path (versions pinned in the run record)
  - training data at the recorded paths, with hashes; the project model gate runs before any model load
paths_written:
  - training code, checkpoints (in the task's own tree, with hashes), the run record, and the rerun script (exact command, environment, data paths/hashes, seed) — machine: primo, task tree per run
processes_services:
  - the training process on primo (GPU job; heavy compute under the primo broker / headroom rule) — no fixed port or unit named in the bundle
sibling_skills:
  - tao-artifacts-keep (SK-0532)
  - tao-dataset-validate-format (SK-0533)
  - tao-finetune-run-model (SK-0534)
  - tao-launch-run-workflow (SK-0535)
  - tao-recipe-validate-transfer (SK-0536)
  - tao-token-execution-run (SK-0537)
  - tao-virtualenv-run-job (SK-0538)
external_services:
  - huggingface.co — model cards/documentation read for the research step; Hub upload only under a separate authorised publish act (auth: the user's HF account), never by default

provenance:
  generated_from: author knowledge + bundle text
  sources: SKILL.md, skill-card.md where present, references/ and bundled scripts/bin where present
  date: 2026-12-20
  verification: authored 2026-12-20 (batch authoring-10)
