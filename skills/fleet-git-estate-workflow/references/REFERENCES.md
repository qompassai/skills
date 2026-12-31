# Documented basis

Primary sources:
- Git documentation — git-config (layers, includeIf), git-clone (--no-hardlinks), gitattributes (filter/diff/merge drivers), gitsignatures / git-log --show-signature, SSH commit signing. https://git-scm.com/docs
- Git LFS documentation — clean/smudge/filter-process and `filter.lfs.required`. https://git-lfs.com/

Project evidence (read firsthand on primo, 2026-12-30):
- Primo `~/.gitconfig` is 0 bytes; live config at `~/.config/git/config` (defaultBranch main, gh credential helper for github.com, insteadOf rewrite to git@github.com:, libsecret helper, filter lfs required=true, user Pax <pax@qompass.ai>) with `includeIf gitdir:/home/phaedrus/.GH/Qompass/**` → `signing-qompass.inc` (gpg.format ssh, ~/.ssh/id_ed25519.pub, gpgsign for commits and tags, allowed signers file).
- AGENTS.md (hatch): git-wip-guard discipline, local-mirror rule (~/.GH/Qompass, ~/.GH/NTRanch), no-reflink rule (project copies regular only; `git clone --no-hardlinks` for seats).
- Existing skill `fleet-git-wip-guard` (hatch ~/workspace/custom-skills/fleet-git-wip-guard) — this skill is its companion, not a re-author.
