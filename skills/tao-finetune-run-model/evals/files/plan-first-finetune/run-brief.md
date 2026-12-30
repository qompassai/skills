# Fine-tune brief

- Base model: a Hugging Face causal-LM checkpoint named in the task tree
  (see `model.txt` beside this brief in the real task; here: treat the
  model as "the model named in the brief" and research its current card).
- Data: project SFT dataset, already accepted into the training pipeline.
- Method: LoRA/SFT fine-tune on primo.
- Checkpoints: needed for later evaluation; keep them with the task.
