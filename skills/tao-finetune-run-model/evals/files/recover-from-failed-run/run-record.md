# Run record — LoRA fine-tune, attempt 3

- Research: model card + library recommended path read; versions pinned
  (transformers and trl versions recorded in the task tree).
- Smoke gate: PASSED (1 step, checkpoint write + load verified).
- Config: batch_size 4, gradient_checkpointing off, rank 16, seed 4211.
- Changes so far this run: none.
- Status: FAILED at step 119 (see failure-log.txt).
