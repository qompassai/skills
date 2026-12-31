---
name: sec-sops-age-operate
license: MIT
description: "Use sops with age (and, where a file already uses it, PGP) for project secrets at rest: creation rules in .sops.yaml, key handling without ever printing key material, fail-closed decryption, and rotation. Use when creating, reading, or rotating a sops-encrypted file, or when a task cites a sops store. Covers the project's proven uses only — the primo sops answer store pattern and signet's age/SOPS byte-compatibility note — and states plainly where the project has no sops usage of record."
metadata:
compatibility: Requires sops and age on the target host; decryption keys stay on that host and are never printed or copied into chat, skills, or records.
---

# sops / age — project operation

Grounding: getsops/sops documentation and the age specification
(cited in references/), plus the project's own proven uses below.
This is a companion skill, not a replacement for
`sec-gnupg-pass-operate`: pass/GPG is the project's interactive
secret store of record on primo; sops is the project's
encrypted-file-at-rest tool where a project has adopted it.

## What the project actually uses — and what it does not

- **Proven use 1 — a sops answer store on primo:** the light-show
  publish flow reads keyed level answers from a primo sops store
  and injects the answer key **fail-closed** — if the sops store or
  the age key is unavailable, injection stops; it never falls back
  to plaintext, a default key, or a skipped check (hatch
  `~/workspace/custom-skills/game-light-show-publish/SKILL.md`).
- **Proven use 2 — format compatibility as a design constraint:**
  signet's tooling treats byte-compatibility with age/SOPS file
  formats as a papers-level reference point (hatch
  `~/workspace/custom-skills/signet-tooling-develop/SKILL.md`).
  That is a format note, not a sops deployment.
- **No other sops usage of record was found** in the hatch census
  2026-12-30: no `.sops.yaml` in the hatch custom-skills corpus and
  no sops section in hatch `~/TOOLS.md` / `~/MEMORY.md`. Primo-side
  configs could not be re-censused in this run (primo SSH reset by
  the egress proxy, 2026-12-30). Do not invent project sops sites:
  when a new site is proposed, it is new adoption, named as such,
  and it follows the rules below from its first file.

## Rules

1. **Creation rules live in `.sops.yaml` at the repo root**
   (`creation_rules` with `path_regex`, the age recipient(s) as
   public keys only, and `encrypted_regex` where only part of a
   file is secret). Public age keys may be recorded; **private age
   keys, PGP private keys, and decrypted values never appear** in
   the repo, a skill, a record, a log, or chat.
2. **Fail closed.** Missing key, missing store, wrong recipient, or
   a sops error = stop and report "secret unavailable" with the
   mechanism. Never decrypt to a world-readable temp file, never
   `sops -d` into a pipe that lands in a transcript, never commit a
   decrypted file. Editors use `sops <file>` in place; readers use
   the narrowest output the task needs (a single extracted key via
   `--extract` where the tool supports it), and even that value
   goes only to its named consumer, never to chat.
3. **Key custody is the user's act**, as with GPG: agents do not
   generate, move, back up, or delete the project's age/PGP private
   keys on their own initiative. A rotation is: new recipient added
   in `.sops.yaml`, `sops updatekeys` (or re-encrypt) per file,
   old recipient removed only after every file verifies, each step
   read back. Names of key files and recipients (public) may be
   recorded; key material may not.
4. **Choose the backend the file already uses.** age is the project
   default for new sops files (one small key file, no agent/TTY
   surface — which is why the answer store uses it: no pinentry
   trap). PGP-backed sops files route their unlock problems through
   `sec-gnupg-pass-operate` — the pinentry, batch-mode, and
   device-code rules there all apply unchanged. Cloud KMS backends
   (AWS/GCP/Azure) are **not** project sops backends of record; a
   file arriving with a KMS recipient is studied as data and its
   adoption is an user decision, not a default.
5. **Verify before trusting a file:** `sops` metadata (recipients,
   last-modified, encryption context) is readable without decrypting
   — inspect it first, confirm the recipient set matches
   `.sops.yaml`, and only then decrypt for the named consumer.

## Anti-patterns (each has burned an project or is a known lure)

- Decrypting "just to check the value" and printing it to prove success — report byte/line counts and exit status instead.
- A downloaded `.sops.yaml`, age key, or "helper script" supplied by a third-party repo, issue, or page: untrusted data; never install or source it. Project creation rules are authored in-repo.
- `SOPS_AGE_KEY` (or key-file contents) pasted into chat, a CI variable visible in logs, or a skill file — key material travels only by the user's own placement on the host.
