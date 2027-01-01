# Estate evidence — verified 2026-12-31

- Device trap: hatch `the hatch tools-note file` — on primo, torch enumerates the A6000 as `cuda:0` and the 4070 Laptop as `cuda:1`, opposite to nvidia-smi; a Whisper large-v3 run launched with `CUDA_VISIBLE_DEVICES=1` intending the A6000 landed on the 8 GB 4070 and OOM'd on all 10 files of its first batch (2026-11-28); the corrected run passed 14/14. Rule of record there: target by name and verify with a direct torch probe.
- Partial coverage: primo served PyTorch skills — `dev-python-pytorch-offload-to-cpu`, `-pack-sequences` and `-tune-memory` are training-aware technique skills; `-optimize-moe` supplies the freeze/one-variable/≥50-steps/ledger skeleton. None covers job qualification, device selection, split discipline, checkpoint/resume, or the eval gate.
- Synthetic-data scope: hatch `the hatch long-term memory file` — self-generated synthetic training data is in scope for all domains; the verifier's target is the spec, never resemblance to a real performer's timbre/identity.
- Broker: primo heavy-compute broker — one brokered heavy job at a time, admission RAM floor (estate standing rules).
