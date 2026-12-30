# Documented basis

Primary sources the SKILL.md rests on, drawn only from the SKILL.md's
own text. The SKILL.md cites no external URL and no external vendor
specification; its basis is the project's own incident record.

- The 2026-09-25 Diver `test`-branch incident recorded in §Purpose:
  `git reset --hard origin/test` wiped uncommitted WIP modifications
  to 7 of the user's files; the content was unrecoverable. This is
  the incident the guard exists to prevent.
- The 2026-12-01 primo mirror incident recorded in §Purpose: in
  `~/.GH/Qompass/lumen`, `git checkout -q origin/main -- .` overwrote
  unstaged edits to at least 20 `.ai/memory/inbox/*.md` files;
  recovery verdict NOT RECOVERED, in
  `~/workspace/lumen-mirror-recovery-20261201/REPORT.md`.
- The AGENTS.md local-mirror rule (cited in §Primo mirrors): a local
  repo exists on primo for everything built or updated on GitHub —
  `~/.GH/Qompass/<repo>` for Qompass AI repos, `~/.GH/NTRanch/<repo>`
  for NTRanch repos.
- The mcprush Git Worktree Manager's script, source-checked at
  adoption (2026-10-21) for §Worktree lifecycle — explicitly NOT the
  origin of rules 1–2: its cleanup force-removes worktrees and copies
  `.env` files automatically, and both behaviours are rejected in the
  SKILL.md.

Internal basis: the SKILL.md's own Workflow, Output Contract, and
Operating Rules sections.
