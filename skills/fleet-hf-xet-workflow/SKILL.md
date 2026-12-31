---
name: fleet-hf-xet-workflow
description: >
  Use for Hugging Face repositories on the project whose large files move through Git Xet: cloning or pushing an HF model/dataset repo, diagnosing a slow or LFS-shaped transfer, checking whether Xet is active, or recovering from a push that rejected a large binary. Ground truth on primo: hf CLI 2.8.0 with hf_xet 1.8.2, HF_HUB_DISABLE_XET is False (Xet on), and HF_HOME is repointed to primo /mnt/bulk2/home/phaedrus/.HF. Covers the Xet-vs-LFS distinction, .gitattributes track rules (filter=lfs is the expected on-disk form for Xet on HF), verification before reporting a transfer done, and the project model-intake gate that still applies to anything downloaded.
license: Apache-2.0
compatibility: "Requires hf CLI with hf_xet and git-lfs on Linux; primo hf 2.8.0, hf_xet 1.8.2, HF_HOME on primo /mnt/bulk2."
metadata:
allowed-tools: Read Bash
---

# Hugging Face Git Xet workflow

## Project layout (verified firsthand, primo, 2026-12-30)

- `hf` CLI **2.8.0**; `hf env` reports **hf_xet 1.8.2**, `HF_HUB_DISABLE_XET: False`, endpoint `https://huggingface.co`. Xet is the active transfer/storage backend for HF repos here — do not debug an HF transfer as if it were plain git or classic LFS without checking this first.
- **HF_HOME** is repointed off the home volume to primo `/mnt/bulk2/home/phaedrus/.HF` (a direct path, not a symlink). Large downloads land on bulk2 by design; a "disk full" on the root volume during an HF job usually means HF_HOME was not in the job's environment — a lane shell that did not inherit it.
- The project's own content-addressed store is **qxet** (skill `ai-mcp-mcp-skill-over-mcp-async-operate-qxet`) — a different system from Hugging Face **Git Xet** despite the near-identical name. Never conflate them in a report: qxet IDs are `qxet:<sha256>`; Git Xet is HF's chunked, deduplicated storage behind git/hf transfers.
- HF uploads are public on every project account. Anything pushed to an HF repo is published — there is no private-by-accident.

## Concepts that decide the work

- **Xet vs LFS:** HF repos historically used Git LFS; Xet replaces the storage layer with content-defined chunking and dedup across files/repos. On disk the repo still looks LFS-shaped: `.gitattributes` tracks large patterns with `filter=lfs diff=lfs merge=lfs -text`, and git-lfs machinery is installed on primo (`filter.lfs.required = true`). `filter=lfs` in `.gitattributes` is the **expected** form for a Xet-backed HF repo, not evidence Xet is off.
- **Two access routes:** (a) git route — `git clone` / `git push` against `https://huggingface.co/<owner>/<repo>` (or the SSH remote), where Xet serves the large files behind the LFS-compatible filters; (b) hub route — `hf download` / `huggingface_hub` (`snapshot_download`, `hf_hub_download`), which uses Xet natively. Choose one route per job and say which; mixing routes into the same tree invites partial-tree confusion.
- **Dedup means size claims need care:** a second model sharing chunks costs far less than its file size. Report both the logical file size and the transferred/stored bytes the tool reports; never promise free space from deleting one repo whose chunks another repo shares.

## Workflow

1. **Preflight, printed before mutation:** `hf env` (Xet present? disabled?), `echo $HF_HOME` (bulk2 path in *this* shell?), `git remote -v` and current branch in the repo, and the repo's `.gitattributes` track rules. A job that cannot show these has not started.
2. **Intake gate first for new artefacts:** anything downloaded from HF passes the project model gate before first load (see MEMORY.md model-intake rule). A fast Xet download does not clear an artefact for use.
3. **Track rules before adding large files:** confirm the pattern is covered in `.gitattributes` (`git check-attr filter -- <file>` → `lfs`) *before* `git add`. A large binary committed without the filter is a history rewrite later; catching it pre-commit is the whole point of this step.
4. **Push/clone with the route named.** Git route: ordinary `git push`/`git clone`; the Xet/LFS filters do the large-file work — never `--no-verify`, never disabling the filter. Hub route: `hf download <repo>` with `--local-dir` only when the task names a tree; otherwise the HF_HOME cache is the home.
5. **Verify before reporting done:** for a push, the remote ref/commit read back plus the file listing on the repo; for a download, the file exists at the expected size and, for a model artefact, its hash/manifest matches the repo's. "Clone exited 0" is not verification of the large files — a smudge/filter failure can leave pointer files, so check that at least the largest file is real content, not a ~130-byte LFS pointer.
6. **Binary-rejected push recovery:** if a push is rejected for a large/binary file, the file entered history without Xet/LFS tracking. Fix the track rule, then rewrite only the unpushed commits that contain it (WIP guard applies to any history surgery), and re-verify with `git check-attr`. Never force-push a shared branch to escape the rejection.

## Hard rules

- Never set `HF_HUB_DISABLE_XET=1`, remove the LFS filter config, or `git lfs install --skip-smudge`-style shortcuts to make a transfer "work" without naming the change and getting a ruling — silently changing the storage backend forks the repo's storage form.
- Never conflate qxet and Git Xet, and never store HF-bound artefacts in qxet (or vice versa) as a substitute route.
- HF tokens follow the project secret discipline: pass store on primo, never in a remote URL, never printed (`hf env` output is safe; a token value is not).
- Public-by-default: before any `hf upload` / push to HF, name the repo and that it will be public. That confirmation is the user's, inside normal push rules.

