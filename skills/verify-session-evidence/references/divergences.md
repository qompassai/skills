# Named divergences from Tan's practice

This standard adopts P-Stack's verification discipline nearly
whole. The divergences below are deliberate, ruled for project
reasons, and recorded so no lane cites her practice against the
project's own law by accident.

1. **The top layer is the user's visual verdict, not a
   cross-family model judge or a 10/10 hill-climb.** Her eval
   playbook grades candidates with a different-model-family judge
   and loops until 10/10. Project law reserves verdicts to the
   user's eye (numeric proxies never carry a visual verdict
   alone; keeper status is the user's alone). So the project keeps
   her blinding and her mechanical rigour, and replaces the model
   judge with sampled human review of the recordings themselves —
   which is also where her own pyramid puts human review: reading
   **evidence**, not work product. There is no agreement
   percentage; the user's sampled PASS/FAIL on real sessions is
   the calibration. (user ruling 2026-12-21: the packet-grading
   calibration method is discarded in its entirety in favour of
   this standard.)
2. **Blinding is kept, the banned-word list is kept — and the
   project's older eval records are not renamed.** Her rule bans
   eval/test/judge/experiment/rubric/score/compare/benchmark/
   candidate/arena in candidate-visible directories and prompts.
   Project performer work dirs follow it from this standard forward.
   The historical records under `~/workspace/skill-evals-20261219/`
   keep their names: they are records, not candidate-visible
   surfaces, and renaming history would falsify it.
3. **The verify CLI ships per target, not per app-repo.** Her
   generated CLI lives inside the app's repo (`.cursor/skills/
   verify-<app>/`, e.g. `control-atlas.mjs`). Project verification
   skills for skills/MCP servers ship their control helper inside
   the verification bundle (`control-<target>` beside
   `VERIFICATION-SKILL.md`, mirroring her verify-atlas shape) and
   are filed into the target skill's own bundle at rollout (see
   rollout-689.md), because most project targets are skills, not
   app repos; a helper is promoted into the target's own tree
   when the target adopts it. The invariant — mechanical steps in
   a shipped, executable helper every agent calls identically,
   with `--dry-run` on destructive commands and prescriptive
   errors — is kept.
4. **Video form.** She attaches 30–60 s review clips /
   Playwright `recordVideo`. Project surfaces are mostly terminal
   and MCP sessions on a headless VM with no browser and no
   terminal emulator; the project route records the real terminal
   session (`script(1)` in tmux) and renders it, raw recording
   preserved. Where a real GUI/browser surface exists (primo),
   her direct routes apply unchanged.
5. **Token-efficiency grading is recorded, not gated.** She
   grades skills on outcome + token efficiency. Project bundles
   record session size/duration as facts; efficiency becomes a
   gate only if the user rules it one.
6. **The decision trail is scoped to multi-phase or unattended
   runs.** Her `show-me-your-work` targets long-running or
   unattended work generally. The project requires `decisions.tsv`
   in a bundle when the run is multi-phase or unattended (the
   689-rollout's batch runs qualify by construction); a single
   short supervised session's trail is its BUNDLE.md. The format,
   the append-only rule, and the transcript audit are adopted
   unmodified where the trail is required.
