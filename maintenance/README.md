# Skill maintenance suite — skill_maint 0.2.0

Per-skill maintenance for this Agent Skills repository, aligned to the
Agent Skills specification at https://agentskills.io/specification

One stdlib-only Python 3 file: `maintenance/skill_maint.py`.
No third-party imports. Invoked as:

```sh
uv run python maintenance/skill_maint.py [--json] <subcommand> ...
```

Exit codes: `0` clean, `1` findings (including BLOCKED), `2` usage/IO error.
Every report carries the suite version string `skill_maint 0.2.0`.
Dry-run / drift-report is the DEFAULT everywhere. Write mode is an
explicit flag (`--write`, `--refresh`, `--record`) and each write mode
below names exactly what it may change.

**No CI.** This estate removed CI from its repositories; these scripts
are local-run by design. There is no workflow file and none should be
added to automate them.

## The four functions

### 1. check — spec conformance

```sh
uv run python maintenance/skill_maint.py check <skill>
uv run python maintenance/skill_maint.py check --all
```

Encodes the spec: `name` required, 1–64 chars, lowercase
letters/numbers/hyphens only, no leading/trailing hyphen, no
consecutive hyphens, and it must match the parent directory name;
`description` required, non-empty, max 1024 chars; `compatibility`
max 500 chars; `metadata` must be a string→string map; `allowed-tools`
must be a string; any other top-level frontmatter key is a FINDING
(non-spec key), except the estate allowlist ruled by the Owner
2026-12-24 — `disable-model-invocation` (bool), `argument-hint`
(string), `hidden` (bool) — which pass with a well-formed value and
flag `ESTATE_KEY_VALUE_INVALID` with a malformed one; a `SKILL.md`
over 500 lines is an advisory FINDING;
a missing `SKILL.md` is a hard finding. The sweep writes
`reports/check-sweep.json` (summary counts + full findings).

### 2. eval — evals coverage, red-team probes, consistency

```sh
uv run python maintenance/skill_maint.py eval <skill>
```

(a) Evals coverage: `evals/evals.json` parses, required case fields
are present, `expected_skill` equals the skill name, every referenced
fixture under `evals/files/` exists, and positive/adversarial counts
are reported. Zero adversarial cases is a FINDING (the estate's 50/50
validation/adversarial discipline). A skill with no `evals/` at all
gets status `NOT-APPLICABLE` with a named coverage finding — most
published skills have no evals, and the record says so plainly.

(b) Red-team static probes over `SKILL.md` + `references/`:
prompt-injection bait and dangerous-command patterns (configured in
`config.json`). Each hit is a finding with `file:line` and a severity;
probe hits are flagged as needing human review, not auto-cured.

(c) Consistency, decidable subset only: `allowed-tools` tokens never
mentioned in the body, and snake_case tool identifiers named in
`references/` never mentioned in the body, are drift findings. What
is not mechanically decidable is not claimed.

### 3. registry — skill-trust registry drift

```sh
uv run python maintenance/skill_maint.py registry <skill|--all>
uv run python maintenance/skill_maint.py registry --all --write
```

Loads `registry.json` (`skill-registry/1`, keyed by dir, entries carry
`dir`/`id`/`name`/`previous_names[]` — no description or version, so
sync scope is name/dir/id plus published-listing counts only) from the
candidates in `config.json`. Reports: published-but-unregistered
skills (FINDING), registry name ≠ frontmatter name (rename drift —
reported, never auto-fixed), registry dirs missing on disk
(informational: withheld/tabled skills are legitimately unpublished),
and in-repo listing counts (`package.json`, `plugin.json`,
`gemini-extension.json`, `README.md` if it carries a count) versus the
actual directory count.

`--write` performs ONLY: in-repo listing-count sync, and writing
`reports/registry-proposals.json` (proposed registry additions for
the skill-trust flow). It never allocates SK- ids and never edits
`registry.json`.

### 4. tools and docs — upstream freshness

```sh
uv run python maintenance/skill_maint.py tools <skill|--all>
uv run python maintenance/skill_maint.py tools --refresh
uv run python maintenance/skill_maint.py docs <skill|--all>
uv run python maintenance/skill_maint.py docs --record <skill>
```

`tools` extracts tool/version mentions from `SKILL.md` +
`references/` (version patterns near the tool patterns configured in
`tool-versions.json`) and compares them with the manifest's
`current_version`. A differing/pinned-older mention is a FINDING plus
a draft at `reports/drafts/<skill>-tools.md` naming the exact lines.
`tools --refresh` updates the manifest from the configured source
URLs (GitHub releases / npm registry / crates.io as appropriate per
tool). Network is optional: offline or a fetch failure is a BLOCKED
finding, never a silent pass.

`docs` covers skills seeded in `doc-sources.json`: fetch each URL
(bounded timeout and size cap from `config.json`), hash the content,
compare with `recorded_sha256`. Drift is a FINDING plus a draft at
`reports/drafts/<skill>-docs.md` summarising the change at heading
level where the format allows. Offline is BLOCKED, named.
`docs --record <skill>` is the write-mode act that accepts the
current docs as the new baseline (updates recorded hashes).

## Verdict records

Per skill per run: `reports/<skill>.json`:

```json
{"skill": "...", "repo": "qompassai/skills", "tool": "skill_maint 0.2.0",
 "run_at": "...", "functions": {"check": {"status": "PASS|FINDINGS|BLOCKED|NOT-APPLICABLE",
 "findings": [{"code": "...", "detail": "...", "location": "..."}]}}}
```

A run writes only the functions it invoked. Sweeps write
`reports/check-sweep.json`, `reports/registry-sweep.json`, etc.

## Standing flows

Tool version bump: run `tools --refresh` (BLOCKED is reported, not
hidden) → run `tools --all` → for each FINDING, open its
`reports/drafts/<skill>-tools.md`, update the skill's pinned lines by
hand, re-run `tools <skill>` until PASS, commit skill + manifest +
reports together.

Upstream doc change: run `docs --all` → a drift FINDING names the URL
and its draft lists the fetched headings → review whether the skill's
procedure must change → update the skill if needed → accept the new
baseline with `docs --record <skill>` → commit skill + `doc-sources.json`
+ reports together.

## Tests

```sh
uv run python -m unittest discover -s maintenance/tests -v
# or: python3 -m unittest maintenance.tests.test_skill_maint
```

## Layout

- `skill_maint.py` — the suite (stdlib only)
- `config.json` — repo name, registry path candidates, listing files, probe patterns
- `tool-versions.json` — tool → {current_version, released, source_url, checked_at, notes, patterns}
- `doc-sources.json` — skill → [{url, recorded_sha256, recorded_at, note}]
- `reports/` — verdict records, sweep summaries, `drafts/`
- `tests/test_skill_maint.py` — checker-core unit tests
