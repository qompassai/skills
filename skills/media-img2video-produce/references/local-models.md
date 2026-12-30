# Local Hugging Face models — feasibility on the user's hardware

Hardware (checked 2026-10-12 via `nvidia-smi` on primo): **RTX 4070
Laptop, 8,188 MiB, is the only GPU attached right now.** The RTX A6000
48 GB eGPU is **not** attached — every A6000 verdict below is conditional
on the user plugging it in. Model facts (parameters, license) come from the
Hugging Face model cards via the HF API on 2026-10-12. VRAM figures are
weights-first estimates (params × bytes/param, before text encoders,
VAE, and activations) unless a card/official claim is named — encoders
for the Wan/Hunyuan families are T5-XXL-class (~9–11 GB bf16) and are
normally CPU-offloaded in low-VRAM runs.

<details>
<summary>Fits the RTX 4070 Laptop 8 GB (attached now)</summary>

| Model | Card facts | Feasibility |
| --- | --- | --- |
| **sky2274/LTX-2.5-uncensored-v1.1-FP8** (I2V) | LTX-2.5 split checkpoint (FP8 transformer 21.5 GB + Gemma-4 12B int8 text encoder + VAEs/upscalers; 7 files, 41.9 GB on disk); publisher licence "unknown", merged-build licence check NOT-CLEARED — internal use only, no external distribution (of record 2026-12-18) | **The designated 8 GB route — user ruling 2026-12-26.** Driven by the project script `bin/local_i2v_ltx25.py` (no ComfyUI dependence; strict component loads; transformer streamed block-by-block from the checkpoint file, never RAM-resident). Weights of record at primo `~/.local/share/models/LTX-2.5-uncensored-v1.1-FP8/` — a permanent home, NOT the HF cache; the HF repo is the survival copy. Measured on primo 2026-12-26 (brokered confirmation runs ×2): the route's standard job (512×768, 49 frames, 30 steps, seed 42, 24 fps) at peak VRAM 2.76 GiB, wall ≈74 min (text conditioning ≈700 s on CPU is the fixed cost; denoise ≈2,617 s; decode ≈1,060 s), output a silent H.264 master, **byte-identical across runs** (sha256 `c298e7ba…`). The two-stage half-res → spatial-upscale → refine flow is NOT implemented (upscaler restored, gated, load-proven only) — the driver runs single-stage at target resolution. Record: hatch `~/workspace/primo-removal-audit-20261225/LTX-ROUTE-VERIFICATION.md` |
| **Lightricks/LTX-Video** (I2V + T2V) | 1.92B params; license "other" (Lightricks open-weights license — read the repo LICENSE before commercial use) | **RETIRED 2026-12-26** — the user's ruling that day moved the designated route to LTX-2.5 (row above) and retired this model's 0.9.8 HF-cache snapshot under E-21; `bin/local_i2v.py` is removed from the skill and the route does not remain as an optional path. What follows is the retired route's record. Formerly **the designated 8 GB route — CONFIRMED 2026-10-12.** Smoke attempt 1 (2026-10-12, bf16, *model* CPU offload, VAE tiling, 512×768, 49 frames) downloaded the model and loaded weights, then OOM'd inside `encode_prompt`: model offload moves the ~11 GB T5-XXL text encoder onto the GPU wholesale, which cannot fit 7.7 GiB usable. The fix is **sequential** CPU offload (layer streaming), the default in the retired `bin/local_i2v.py`; the confirming run completed on primo 2026-10-12 09:07 PDT with rc=0 — 49 frames in 89 s, output `~/img2video-smoke/ltx_lattice_smoke.mp4` (324,417 bytes), receipt in `~/img2video-smoke/smoke_receipt.json`. Near-real-time design; the only local model that is fast on 8 GB |
| **Wan-AI/Wan2.1-T2V-1.3B** | 1.42B params; Apache-2.0 | Official project claim: T2V runs in 8.19 GB VRAM. Fits; 480p drafts. Text-to-video only at this size (no 1.3B I2V in 2.1) |
| **zai-org/CogVideoX-2b** | 1.69B params; Apache-2.0 | Fits with CPU offload + VAE tiling. Older/weaker than LTX and Wan — listed for completeness, not recommended |
| **lllyasviel/FramePackI2V_HY** | 12.87B params (HunyuanVideo backbone); card states **no license** — project code is Apache-2.0 but treat the weights as bound by Tencent's Hunyuan terms until checked (UNVERIFIED) | Designed explicitly for long-form I2V on ~6 GB VRAM via aggressive offloading — fits, but slow; its niche is minute-long clips, not vignettes |

</details>

<details>
<summary>Needs the RTX A6000 48 GB (not currently attached)</summary>

| Model | Card facts | Feasibility |
| --- | --- | --- |
| **Wan-AI/Wan2.2-TI2V-5B** | 5B-class; Apache-2.0; one model does T2V + I2V at 720p | **RUNS on the A6000 — MEASURED 2026-10-12** (head-to-head vs LTX, `~/workspace/wan22-headtohead/`): use the `-Diffusers` repo (32 GB download). I2V at 704×1280, 49 frames, 50 steps, guidance 5.0, bf16 + VAE fp32: 267 s generation (4:52 wall), torch peak 22.15 GiB with **model CPU offload — required**: fully resident OOM'd the 46 GB card (43.7 GiB in use; the UMT5-XXL encoder + fp32 VAE ride along). Loader wrinkle: diffusers 0.41.0's `WanPipeline` is T2V-only (no `image` arg) despite `model_index.json` naming it — load via `WanImageToVideoPipeline`; needs `ftfy` + an export backend (opencv) in the venv. Quality: performs a real two-handed action with push-in at native 720p-class while holding character identity — a clear tier above LTX; narrows but does not close the Hailuo gap (no distinct tool/squeeze beat, 2 s takes). 8 GB: not attempted; GGUF Q8 + offload remains unproven |
| **Wan-AI/Wan2.2-I2V-A14B** | MoE 2×14B experts; Apache-2.0 | GGUF Q4 ≈ 17 GB → A6000 yes. 8 GB: no practical route |
| **Wan-AI/Wan2.1-I2V-14B-480P** | 16.39B params; Apache-2.0 | bf16 ~33 GB → fits 48 GB. Superseded by 2.2 for new work |
| **tencent/HunyuanVideo** | ~13B class; Tencent Hunyuan Community License ("other" — check its territory and use clauses before commercial use) | A6000 with FP8/offload is the standard community setup. 8 GB: not practical |
| **hunyuanvideo-community/HunyuanVideo-1.5** (720p T2V) | 8.33B params; same Tencent license family | A6000 comfortable. 8 GB: GGUF/offload only, slow |
| **Skywork/SkyReels-V2-I2V-14B-540P** | 16.39B params; custom license ("other") | A6000 yes (or GGUF). Anime-adjacent tuning makes it interesting for this pipeline once the eGPU is attached |
| **zai-org/CogVideoX-5b-I2V** | 5.63B params; custom CogVideoX license ("other" — not Apache, unlike the 2B) | A6000 yes; 8 GB with offload is feasible but the model is a generation behind |

</details>

<details>
<summary>MiniMax H3 — open weights, license-closed in the US (do not run)</summary>

`MiniMaxAI/MiniMax-H3` is real and on the Hub (verified via HF API
2026-10-12): 33.12B params, pipeline `image-text-to-video`, diffusers
support (`library_name: minimax-h3`), native synchronized audio, and a
**MiniMax H3 Community License Agreement** (not Apache — read it before
commercial use). Size verdict (CORRECTED 2026-10-26, MiniMax H3 bundle review): bf16
weights ≈ 66 GB fit **neither** card; FP8 ≈ 33 GB fits the A6000. The
earlier flat "no" for the 8 GB 4070 was wrong in mechanism: the
Comfy-Org repack (pruned INT8 Ref2VA UNet ≈ 21 GB + NVFP4 AWQ
Qwen3-VL-32B encoder ≈ 15.7 GB + VAEs ≈ 5.8 GB, ~44.5 GB total)
*streams* through 8 GB via ComfyUI offloading at 0.2–0.4 MP with a
4-step distilled turbo LoRA — executable on primo's 4070 (its 62 GB
system RAM is good streaming headroom), but not resident and not fast;
on the A6000 the set is nearly resident and 768p base + full step
counts become reachable. **License verdict (dispositive): the MiniMax
H3 Community License Agreement excludes the United States (also the
EU, UK, and South Korea) from its territory grant — §I.5/§II, with
§V.4 covering the works AND their outputs — and §V.3 bars using
outputs to improve other AI models. This US-based project holds no
community-license grant to run these weights: DO NOT RUN local H3
weights, in any repack (the Comfy-Org quantizations inherit the same
terms). The lawful H3 route is the MiniMax API (see
`references/provider-matrix.md`), a different instrument. Full record:
`~/workspace/minimax-h3-20261026/SUPPORT-REVIEW.md`.**

</details>

<details>
<summary>How local runs are executed here</summary>

- **Route move (2026-12-26, user ruling):** the designated local
  route is now LTX-2.5 via `bin/local_i2v_ltx25.py` (see the table
  above). The interpreter below is unchanged — the same venv serves
  the new driver; PyAV (`av` 19.1.0) was added to it for the LTX-2.5
  driver's H.264-CRF-18 image conditioning. Run the driver with
  `CUDA_DEVICE_ORDER=PCI_BUS_ID` so its `cuda:0` is the RTX 4070.
  The bullets below that name `bin/local_i2v.py` or the LTX-Video
  HF-cache snapshot describe the retired 0.9.8 route and are kept
  as its record.
- Proven interpreter on primo: `~/img2video-smoke/.venv/bin/python`.
  ~~(uv venv, `--system-site-packages`: system torch 2.14.1 + diffusers
  0.41.0, verified 2026-10-12)~~ — superseded 2026-12-22: the seat was
  restored 2026-12-22 (D2) as a standalone venv, CPython 3.13.18, and
  the LTX confirmation run that night (run_rc=0, 49 frames, sequential
  offload on the 4070; record hatch
  `~/workspace/ltx-weights-restore-20261222/RECORD.md`) proved this
  dependency set — a restore must install **all** of it, not just
  torch + diffusers (the dry-run smoke set failed three successive
  missing-module legs: transformers, then tiktoken):
  ~~torch 2.15.0+cu132, diffusers 0.41.0, huggingface_hub, safetensors,
  transformers 5.27.1, accelerate 1.16.0, tokenizers 0.23.3,
  tiktoken 0.14.0, sentencepiece 0.2.3, imageio + imageio-ffmpeg,
  protobuf 7.37.1~~ — **superseded 2026-12-22 by the cu135 adoption
  below** (user ruling 2026-12-22 07:29 PT). That environment is
  preserved untouched as the fallback of record at primo
  `~/img2video-smoke/.venv-2.15-cu132-20261222`.
  **Route of record (adopted 2026-12-22): torch 2.16.0+cu135** from
  https://download.pytorch.org/whl/cu135, with the same companion set:
  diffusers 0.41.0, transformers 5.27.1, accelerate 1.16.0,
  tokenizers 0.23.3, tiktoken 0.14.0, sentencepiece 0.2.3,
  imageio[ffmpeg] (imageio 2.39.0 + imageio-ffmpeg 0.8.2),
  protobuf 7.37.1; huggingface_hub ends at 2.8.0, safetensors 0.8.0,
  triton 3.9.0. Adoption evidence: the dual-arm trial (hatch
  `~/workspace/ltx-rust-trial-20261222/RECORD.md` — Arm P
  ADOPT-candidate) plus the post-swap confirmation run on the live
  venv (broker job `ltx-i2v-adopt-cu135-20261222`, gpu-4070,
  run_rc=0; clip sha256 `d99d4a99…`, byte-identical to the trial's
  Arm P clip; ffprobe h264 512×768 24 fps 49 frames).
  **The companion set is NOT jointly resolvable — install it LAYERED,
  in this order** (uv pip into the venv; the venv has no pip):
  (1) `uv pip install --index-url https://download.pytorch.org/whl/cu135 torch==2.16.0`;
  (2) `uv pip install diffusers==0.41.0` — diffusers 0.41.0 declares
  huggingface_hub<2.0, so this pass lands hub 1.33.0;
  (3) `uv pip install transformers==5.27.1 accelerate==1.16.0 tokenizers==0.23.3 tiktoken==0.14.0 sentencepiece==0.2.3 "imageio[ffmpeg]" protobuf==7.37.1`
  — transformers 5.27.1 requires huggingface_hub>=2.4, so this pass
  raises hub to 2.8.0, past diffusers' declared <2.0 bound. The
  hub-range conflict is real in the package metadata and harmless in
  the proven runs; a single-pass resolve fails, which is why the
  layering is the procedure, not a preference.
  Pre-flight before a run: `LTXImageToVideoPipeline` imports, the
  snapshot tokenizer loads offline as T5Tokenizer, `export_to_video`
  imports. System python3 has torch but **no** diffusers — do not use
  it bare.
- Retired route's driver defaults (record only): `bin/local_i2v.py`
  defaulted to bf16, `--offload-mode sequential`
  (layer streaming — the mode that survives 8 GB; `model` offload
  OOM'd in the 2026-10-12 smoke, see the LTX row above), VAE tiling,
  512×768, 49 frames, 30 steps, seed 42. `--offload-mode none` only
  makes sense on the A6000. The sequential-offload shape is confirmed
  twice over: the 2026-10-12 smoke (rc=0, 49 frames) and the
  2026-12-01 cure run (rc=0, 49 frames, 30 steps in 74 s on the 4070;
  record `~/workspace/skill-card-audit-20261201/buildout/CURE-IMG2VIDEO.md`).
  Cache gotcha (proven 2026-12-01): the primo HF cache held the complete
  LTX snapshot (27 G, no `.incomplete` blobs) but an empty `refs/` dir,
  so offline loading failed with "not fully cached locally" — the cure
  was writing the snapshot hash into
  `models--Lightricks--LTX-Video/refs/main`. Export-backend note:
  ~~the smoke venv has no `imageio`/`imageio-ffmpeg`, so diffusers
  exports the raw clip via its legacy OpenCV backend as
  **mpeg4**/yuv420p~~ — superseded 2026-12-22: imageio[ffmpeg] is
  installed (see the dependency set above) and the confirmation
  clip exported directly as h264/yuv420p; the FINISH stage
  (`assemble_clips.py`) still owns the final phone-playable shape.
- Retired route only: its weights landed in the standard HF cache
  on first use (LTX ≈ 5 GB download). The LTX-2.5 route's weights
  sit in the models home (see its table row) and the driver runs
  offline (`HF_HUB_OFFLINE=1`); nothing about a local run phones
  home.
- Vulkan note: these are CUDA workloads; the VK_ICD pinning rule for
  primo does not apply. Do pin CUDA visibility if the iGPU ever
  enumerates as a compute device in a future setup.

</details>
