# Documented basis

Primary sources:
- Hugging Face — Git Xet / storage backend docs: Xet chunking and deduplication, hf_xet integration in huggingface_hub, HF_HUB_DISABLE_XET. https://huggingface.co/docs/huggingface_hub/package_reference/environment_variables and https://huggingface.co/docs/hub/xet (checked 2026-12-30).
- Hugging Face Hub docs — repositories, .gitattributes/LFS-compatible track rules, hf CLI. https://huggingface.co/docs/hub/repositories and https://huggingface.co/docs/huggingface_hub/guides/cli
- Git LFS documentation for the on-disk filter form Xet-backed repos retain. https://git-lfs.com/

Project evidence (read firsthand on primo, 2026-12-30):
- `hf --version` → 2.8.0; `hf env` → hf_xet 1.8.2, HF_HUB_DISABLE_XET False, ENDPOINT https://huggingface.co.
- HF_HOME repointed direct to primo `/mnt/bulk2/home/phaedrus/.HF` (MEMORY.md, 2026-12-29 entry; directory present on bulk2).
- Primo git config carries `[filter "lfs"] required = true` (see fleet-git-project-workflow references).
- Project qxet skill `ai-mcp-mcp-skill-over-mcp-async-operate-qxet` documents the separate project store whose name this skill explicitly disambiguates.
