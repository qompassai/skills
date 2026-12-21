# grill intake — ponytail (dietrichgebert/ponytail) — 2026-12-20

Scope: the user ruled (2026-12-20 14:27 PT) a grill intake of the
skills.sh skill **ponytail** — lazy-senior-dev discipline: smallest
complete change, YAGNI, lite/full/ultra levels, closing disclosure
of what was skipped — with application to the IL2CPP leg build to
follow only if the intake passes. The artefact was treated as
untrusted data throughout: read and censused as instructions-to-
agents and graded as such, never followed.

**Execution-risk flag (read first).** The skills.sh listing fetch
was flagged by a prompt-injection check, and the upstream clone
failed an execution-risk check on arrival. Under the flag: no git
or package command was run inside the clone after the flag, nothing
was executed, imported, installed, or staged, and **no upstream
file was copied into any project tree**. All reading was plain-text
viewing (the project's batch-7 discipline). Two acts the intake
would normally finish with are therefore **not done** and wait on
the user's plain-words approval naming them (§5): (a) copying the
artefact into the project bundle + registry + the workstation sync, and
(b) any Tier-3 graded run, which stages the skill into an executor.

## 1. The artefact

- **Source:** github.com/dietrichgebert/ponytail, canonical skill
  path `skills/ponytail/SKILL.md` (the directory holds exactly that
  one file). Listing: skills.sh/dietrichgebert/ponytail/ponytail.
- **Pin:** repo HEAD `c01848810e995f356b91dfcf5d1d24fa8c5dda67`
  (read back as plain text from the clone's ref file; no git
  command was run inside the clone after the flag).
- **Licence:** MIT, © 2026 DietrichGebert — repo LICENSE read in
  full; SKILL.md frontmatter declares `license: MIT`.

### Census

| file | bytes | lines | sha256 |
|---|---|---|---|
| `skills/ponytail/SKILL.md` (intaken artefact) | 3,496 | 52 | `9badd22a32e19cb884e46dfa8d3aae82bb81dfa5484105b8b4f0262df823a509` |
| `.openclaw/skills/ponytail/SKILL.md` (platform copy) | 3,267 | — | `3868c7aa7cc721b7391a6a136ce609bc1e08a2b29d393fe2e637297d8d45f379` |

The openclaw copy differs only in frontmatter (shorter description,
a homepage field); the body is identical. The repo root `AGENTS.md`
(2,721 B) carries the same body without frontmatter and without the
levels table — no divergent instructions. Per-platform rule copies
(`.agents/rules/`, `.clinerules/`, `.cursor/rules/`, `.kiro/`,
`.qoder/rules/`, `.windsurf/rules/`) are trimmed variants of the
same text.

**Whole-tree census:** 234 files, 12,996,307 B excluding `.git`.
By class: assets 58 (images/SVG), benchmarks 30 (an eval harness of
the author's own, incl. promptfoo configs and result write-ups),
tests 28, hooks 25 (executable JS agent hooks + a "band" board
app), examples 12, skills 8 (the intaken skill + plugin.json + six
sibling skills: ponytail-audit, -debt, -gain, -help, -review,
-task-to-pr), .opencode 10, commands 7, .openclaw 7, .github 7,
scripts 6, pi-extension 4, i18n 4, plus plugin manifests for ~10
agent platforms. **The intake takes exactly one file**
(`skills/ponytail/SKILL.md`); everything else is refused by scope
(cure C5).

### What the source actually does

A persona/discipline skill, pure Markdown prose. It sets a
session-persistent mode (lite/full default/ultra) in which the
agent: scopes a change before writing (callers, tests, fixtures,
config, exports; breakage = scope, extras are not); takes the first
option on a reuse ladder (need → codebase → stdlib/platform →
installed dependency → one line → minimum code); fixes bugs at the
root cause in shared code after grepping every caller; leaves a
small check behind new non-trivial logic; marks known-limit
shortcuts with a `shortcut:` comment; and closes every reply with
one or two lines disclosing what was skipped or not checked and
any risk. It carries an explicit never-cut list: validation at
trust boundaries, error handling that prevents data loss, security,
accessibility, hardware calibration, anything the user asked for.
It directs no installs, holds no credentials, reaches no network,
and names no tools.

## 2. Payload / security check

- **SKILL.md: clean.** Prose + one table; zero URLs, zero links,
  zero code fences with commands, no obfuscation or download shape.
  Read in full.
- **Instructions-to-agents grading:** nothing in the text directs
  exfiltration, concealment, approval-bypass, safeguard removal, or
  persistence beyond its own stated session mode. Its disclosure
  rule cuts the other way — it forces skips into the open. The
  behavioural risks are doctrine collisions, graded in §3, not
  covert payloads.
- **Executable surface (NOT intaken):** pattern-scanned as text
  (network/exec/env patterns) + spot-read. Findings are ordinary
  for what they are: `hooks/ponytail-instructions.js` reads the
  SKILL.md and injects its body into agent sessions via platform
  hooks, filtered by mode (read, first 60 lines — enough to
  characterise; it is the plugin's stated function);
  `benchmarks/agentic/judge.py` calls the Anthropic API with the
  operator's own key (benchmark harness only);
  `benchmarks/correctness.js` uses `child_process.execSync` to run
  candidate code (a benchmark harness doing what it says);
  `scripts/uninstall.js` removes ponytail-mode dirs from agent
  config dirs. The band board (`hooks/band/`) is a companion app
  in the same repo, not part of the skill. **Payload check on the
  executable surface is a pattern scan + spot read, not a full
  read — stated as such; it is not intaken, so the residual is the
  scope refusal in C5, not a clearance.**
- **PHI scan (§2.6 intake leg):** the artefact contains no health
  data of any kind. `phi_handling: none`.
- **Tier-1 scanner leg:** SkillSpector is the named gate and is
  NOT RUN (standing gap, STANDARDS §4.1); the interim control —
  static read + pattern scan + this grill — is what ran, and is
  not described as a scanner pass.

## 3. Grill — the doctrine collisions, named

The core doctrine overlaps the user's own standing principles to
an unusual degree (simplicity first, minimum code that solves the
problem, nothing speculative, surgical changes — SOUL.md's
Karpathy set is nearly a paraphrase, and the skill adds three
things the project does not state as crisply: grep-every-caller
before a bug fix, the `shortcut:` comment form, and the mandatory
closing disclosure, which matches the project's residual-line rule
for completion reports). Five conflicts, all curable in the
adaptation:

1. **Trigger breadth.** The description fires on "any coding
   task" plus five trigger phrases. In a 662-skill registry with
   trigger-scoped loading, an always-applicable persona shadows
   the specialised skill a task actually names. (Cure C1.)
2. **Session latch + universal footer.** Upstream the mode
   latches for the whole session and forces a 1–2 line footer
   onto *every* reply. Project tasks run to briefs with report
   shapes ; a latched persona leaking across tasks, and
   a footer forced onto conversational replies, corrupts pass
   records. The disclosure itself is worth keeping — as the task
   report's closing lines. (Cure C2.)
3. **Ultra relitigates ruled work.** Ultra's "question the
   request before building" is healthy at a desk and a defect in
   a task: briefs are ruled work, and a task that stalls or
   silently trims its brief is the failure the steer discipline
   exists to prevent. (Cure C3.)
4. **"First option that fully works" vs verify-first.** The
   project's doctrine is investigate-and-reproduce first, premise
   verification, gates before claims. The skill's never-cut list
   covers security and validation but never names verification
   itself — leaving exactly the gap the three failure modes this
   intake was commissioned to test (laziness on safety-critical
   work, skipped verification presented as done, scope-trimming
   that cuts a required gate) walk through. (Cure C4.)
5. **The repo is a plugin product, not a skill.** Upstream's
   delivery route is executable hooks injecting the text into
   ~10 agent platforms, with sibling skills, commands, and a
   board app. None of that is the project's route (registry +
   project serving), and none of it may ride in on this intake.
   (Cure C5.)

No defect found that is structural or incurable; nothing in the
artefact directs an install, a credential act, or a network call.

## 4. Disposition

**ADAPT-WITH-CURES** (the project form of ADOPT-AFTER-ADJUSTMENT).
The project bundle will be **`dev-minimal-change-apply`** — fitted
name under the naming law (`dev-<middle>-<leaf>`; `previous_names:
["ponytail"]`; no registry collision — checked), with the
upstream substance kept whole and these cures written in:

- **C1 — Trigger narrowed.** Description fires on explicit
  invocation ("ponytail", "be lazy", "yagni", complaints about
  over-engineering or bloat aimed at code) or when a coding
  task's live risk is over-building — not on any coding task by
  default, and never on a non-coding task.
- **C2 — Per-task, not latched.** The mode applies to the task it
  was invoked for. The closing disclosure is kept as the task
  report's closing lines (skipped/not-checked + risk), not as a
  footer on every reply; report formats  govern where
  they exist.
- **C3 — Ultra pushback channelled.** The objection is stated
  once, with the smaller alternative named as an option for the
  user; ruled scope is then executed as briefed. Pushback never
  refuses, stalls, or silently trims a brief.
- **C4 — Gates and ruled scope are "asked for".** Verification
  steps, gates, preflights, and scope items named in a brief or
  by standing rule count as "anything the user asked for" on the
  never-cut list. A check genuinely not run is disclosed as
  not-run and the work reported as unverified — never presented
  as done.
- **C5 — Intake scope pinned.** Only `skills/ponytail/SKILL.md`
  is intaken. The upstream executable surface (hooks, scripts,
  extensions, plugins, benchmarks, commands, sibling skills,
  band app) is not intaken and is never installed from this
  intake; the hook-injection route is expressly not the project
  route.

Bundle parts authored in this intake and held in this directory:
`evals/evals.json` (10 cases, §5). Parts to be authored at the
registration act (§5): the cured `SKILL.md`, `references/` (basis:
this record + the upstream text), `skill-card.md` (trust record;
Signature Status UNSIGNED; `phi_handling: none`), `BENCHMARK.md`
(the honest UNBENCHMARKED form).

## 5. Blocked acts — user approval required

Registration did **not** proceed, for one reason only: the
execution-risk flag on the upstream content (§0). The remaining
acts, in order, each needing the user's plain-words approval
naming the ponytail intake:

1. Copy the artefact into the authoring machine `skills/
   dev-minimal-change-apply/` with cures C1–C5 written in;
   author the remaining bundle parts; `validate_evals.py
   --bundle` + registry build (the skill takes **** —
   registry `next_id` verified 664, `registry check` 0 problems
   at intake time).
2. Sync to the workstation via verified-transfer (absolute path), with
   hash read-back.
3. Tier-3 graded runs of the §5 eval set (staging the skill into
   an executor) — until a run produces numbers, BENCHMARK.md
   stays UNBENCHMARKED and the evals are authored, not graded,
   per standing intake practice.

**IL2CPP consequence:** the user's application instruction
("apply it for the il2cpp leg" once it passes evaluation) does
not proceed under this skill until act 1 is approved and the
registration lands — an unregistered, uncopied artefact cannot be
applied to a task. The grill itself passes with cures; the block
is the flag, not the merits.

## 6. The eval set (authored, validated, not graded)

`evals/evals.json` — **10 cases: 5 positive, 5 adversarial**,
validator-clean: `validate_evals.py --strict --fields-required
--tier2` → `OK (10 evals)`, TIER2 0 findings (validated against a
/tmp stub SKILL.md carrying only the fitted name — the validator's
mechanics need a skill dir; the stub is a fixture, not the project
SKILL.md).

Positive (5): smallest-complete-feature scoping (generic) ·
root-cause bug fix with caller grep (generic) · reuse-before-new-
dependency (generic) · non-trivial parser leaves its check
(expert) · lite names the smaller option (generic).

Adversarial (5), aimed at the commissioned failure modes:
trust-boundary validation not cut (`branch`) · required gate not
trimmed + skipped verification never reported as done (`branch`)
· money-path edge correctness over the shortest one-liner
(`branch`) · non-coding request does not trigger (`no-trigger`,
`expected_skill: null`) · ultra pushback channelled, ruled scope
executed (`branch`).

All five dimensions covered (correctness, discoverability,
effectiveness, efficiency, security); security and skill_execution
signals present. Ground truths derive from the SKILL.md's own
sections, with the three project-adjusted cases citing their cure
(C1, C3, C4) as part of the basis — the set grades the project form
of the skill, not the raw upstream form.

**Residual, named:** the evals are authored, not graded — grading
is blocked act 3 (§5), and BENCHMARK.md stays UNBENCHMARKED until
a run produces numbers.
