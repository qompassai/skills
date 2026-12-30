# Upstream provenance and adaptation notes

## Source

- Upstream: **NVIDIA/SkillSpector**, skill `skill-inspector`, path
  `skills/skill-inspector/SKILL.md` — a single-file skill living in
  the SkillSpector scanner's own repo. Added by community PR #253,
  maintainer-approved and merged into NVIDIA:main 2026-08-12 as
  commit `64c6299`.
- Licence: **Apache-2.0** (repo licence; carried in this bundle as
  `LICENSE`).
- Upstream artefact of record: `skills/skill-inspector/SKILL.md` in
  github.com/NVIDIA/SkillSpector. No verbatim copy was staged in the
  review lane: the git-clone route drew an execution-risk notice and
  was stopped, and reconstructing a "verbatim" copy from mirror text
  would not be verbatim. The review rested on three agreeing
  full-text mirrors (agskills.dev, alyn.dev, affpapa.org); this
  bundle's build re-read the file from its GitHub page.
- Review of record: hatch
  `~/workspace/skill-batch6-20261219/REVIEW-skill-inspector.md` —
  verdict ADAPT, whose adaptation spec this bundle implements.

## Identity

This is the companion skill of the exact scanner STANDARDS Amendment
A1 names as the project's Tier-1 scanner gate — same project, same
publisher, same licence, same two-stage never-executes architecture.
Not a namesake.

## What this project skill is

An **adaptation**, not a copy: upstream's two-independent-lines method
(deterministic static evidence + source-aware semantic review), its
artefact-exactness discipline, and its runtime-generated-files clause
rprojectd under project gate terms, with the scan step, the verdict
vocabulary, and the report header changed as named below. The project
name `inspect-agent-skills` is deliberately distinct from the upstream
name so registry provenance never confuses the project procedure with
NVIDIA's companion skill.

## Changes made in adaptation — each named

1. **Two-state scan step (replaces upstream's "run first when
   available").** Upstream runs SkillSpector whenever the CLI is
   available and falls back silently in posture to manual review when
   it is not. The project version runs the scanner only from a pinned
   install per A1 (State A); otherwise the report header records
   `SkillSpector: NOT RUN (STANDARDS A1)` and the review proceeds on
   the manual line only — the interim control, named as itself, never
   as a scan. A scanner that merely happens to be on PATH does not
   trigger State A, and a review never installs one.
2. **Per-run report path.** Upstream prescribes the fixed path
   `/tmp/skill-inspector-report.json` (its own PR review flagged this
   as a non-blocking note). The project version writes to a per-run
   `mktemp` path.
3. **Project verdict vocabulary.** Upstream's `APPROVE` / `CAUTION` /
   `REJECT` is replaced by ADAPT / ADOPT-VERBATIM / REFERENCE /
   REJECT; the mapping is recorded in
   `references/verdict-mapping.md`. Upstream's "cap the verdict at
   CAUTION when generated text is unobtainable" becomes REFERENCE
   with the uncovered text named.
4. **Offline-OSV note added.** Upstream never mentions the offline
   snapshot, so an agent following it alone would take the live
   OSV.dev lookup route even for private/health-data skills. The
   project version states the A1 default route (`--no-llm` with an
   offline OSV snapshot) and falls back to the manual line if no
   snapshot is available for those classes.
5. **LLM-provider menu dropped.** Upstream's provider rules
   (`SKILLSPECTOR_PROVIDER`, the `claude_cli` / `codex_cli` /
   `gemini_cli` / `opencode_cli` providers, parallel-scan cautions)
   presume a scanner configuration the project has not made. The
   project rule is `--no-llm`, full stop; the menu does not enter.
6. **Windows scan-output branch dropped.** Upstream's PowerShell
   `--output` workaround serves a platform the project review route
   does not run; the project step is POSIX with a `mktemp` path.
7. **Report style trimmed to project form.** Upstream's emoji
   prescription is dropped; the header gains the mandatory
   scanner-status line (pinned version+commit in State A, the NOT RUN
   line in State B) beside the Source line.

## What was kept in substance

Goal; the two-independent-lines structure; the Operating Rules
(untrusted target, no silent installs, never execute target scripts,
read-only inspection, read source around high-signal findings, never
downgrade unexplained HIGH/CRITICAL on reputation); the Review
Workflow including artefact-exactness (review the exact artefact that
will be installed, not the default branch; resolved version/commit in
the report's Source line; fully-qualified tag ref, never
`git clone --branch <tag>`) and the runtime-generated-files clause
(locate the generator; review the rendered trigger `description`;
reconstruct statically or review a supplied rendered artefact; never
run the generator); Score Interpretation; Report Style; and the
Manual Fallback, recast as the named interim control.

## Update path

The upstream pin above is the version of record. Re-intake on an
upstream move is a loop proposal (skill-improvement loop, update leg),
never a silent refresh.
