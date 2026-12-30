# Skill Card: dev-lua-stylua-format

## Description: Format Lua with StyLua the project way: one stylua.toml per tree carrying the Tiger Style values, a pinned StyLua version, format-as-gate with --check in lanes, and a diff-noise-safe adoption route for unformatted trees — format in its own commit, never mixed with behaviour changes. Use when setting up, pinning, gating on, or adopting StyLua in a Lua tree. Trigger keywords: StyLua, stylua.toml, .stylua.toml, format gate, stylua --check, adoption.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination).

## Use Case: Format Lua with StyLua the project way: set up, pin, gate on, or adopt StyLua in a Lua tree — one stylua.toml per tree carrying the Tiger Style values, a pinned StyLua version, format-as-gate with --check in lanes, and a diff-noise-safe adoption route for unformatted trees (format in its own commit, never mixed with behaviour changes).

## Requirements / Dependencies:

- StyLua binary at the pinned version (project pin of record: StyLua 2.7.0; the 2.6.0 adoption rode branch pax/stylua-260-adoption-20261208)
- stylua.toml (or .stylua.toml) committed at each Lua tree's root
- git (dedicated formatting-only commits; .git-blame-ignore-revs)
- dev-lua-tiger-style-apply-tiger-style (owns the style values this skill applies)

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** A tree without its own config silently inherits whatever an ancestor directory carries — an unconfigured tree masquerading as a default

**Mitigation:** Commit stylua.toml at each tree's root; a tree without one is treated as a defect, not a default

**Risk:** The same config under two StyLua versions can produce different bytes, so an unpinned or smuggled version change silently changes the format

**Mitigation:** Pin the version beside the config or in the tree's gate script; upgrading StyLua is its own change — bump, reformat the tree in one commit, read the diff for semantic surprises, run --verify

**Risk:** Formatting folded into behaviour changes, hand-formatting against the config, or a reason-less .styluaignore entry creates diff noise and holes in the gate

**Mitigation:** Surgical diffs and mechanical formatting are always two commits; generated/vendored exclusions go in .styluaignore with the reason named per entry

## Reference(s):

- [references/REFERENCES.md](references/REFERENCES.md)
- SKILL.md sections: 'The config — one file per tree, values from the guide'; 'Pinning — the version is part of the format'; 'Adoption without the diff-noise explosion'; 'Format as a gate'
- skill:§The config — one file per tree, values from the guide
- skill:§Pinning — the version is part of the format
- skill:§Adoption without the diff-noise explosion
- skill:§Format as a gate
- file:evals/files/format-unformatted-tree/code/player.lua
- SKILL.md sections: 'Format as a gate'; 'Scope rules'; 'The config — one file per tree, values from the guide'
- skill:§Scope rules
- file:evals/files/fix-failing-check-gate/stylua.toml
- SKILL.md sections: 'Pinning — the version is part of the format'; 'Format as a gate'; 'Adoption without the diff-noise explosion'
- file:evals/files/upgrade-stylua-version/gate.sh
- SKILL.md sections: 'Scope rules'; 'The config — one file per tree, values from the guide'; 'Format as a gate'
- file:evals/files/exclude-vendored-tree/vendor/third_party_lib.lua
- SKILL.md section: 'Scope rules'

## Skill Output:

**Output Type(s):** stylua.toml configuration carrying the project values, formatted Lua tree (one dedicated formatting-only adoption or upgrade commit), gate result (stylua --check exit 0; --verify AST proof on adoption runs and version bumps)

**Output Format:** Lua source files formatted in place under the committed config, with the version pin recorded beside the config or in the tree's gate script

## Evaluation Summary:

Benchmark verdict: UNBENCHMARKED (full report: BENCHMARK.md)

| Dimension | Score | Band | Basis |
|---|---|---|---|
| Security | N/A | N/A | security N/A (no graded eval declares this signal) |
| Correctness | N/A | N/A | accuracy N/A (no graded eval declares this signal) |
| Discoverability | N/A | N/A | skill_execution N/A (no graded eval declares this signal) |
| Effectiveness | N/A | N/A | goal_accuracy N/A (no graded eval declares this signal); behavior_check N/A (no graded eval declares this signal) |
| Efficiency | N/A | N/A | skill_efficiency N/A (no graded eval declares this signal); token_efficiency N/A (no graded eval declares this signal) |

| Tier | Purpose | Status | Evidence |
|---|---|---|---|
| 1 | Schema and cross-field validation of the eval set | PASSED | validate_evals.py: 5 evals, 0 findings (schema + cross-field checks) |
| 2 | Within-set quality checks: near-duplicate questions, identical ground truth | PASSED | tier2_checks (validate_evals.tier2_checks): 0 findings |
| 3 | Graded runs scored from result records against grade sheets | NOT RUN | no result records under /home/hatch/workspace/skill-evals-20261219/runs |

## Skill Version: sha256:5c14efb889ad (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED
