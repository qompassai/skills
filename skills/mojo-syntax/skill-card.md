# Skill Card: mojo-syntax

## Description: Help to write Mojo code using current syntax and conventions. Always use this skill when writing any Mojo code, including when other Mojo-specific skills (e.g., mojo-gpu-fundamentals) also apply. Use when writing or reviewing Mojo code, translating projects to Mojo, or otherwise generating Mojo. Use this skill to overcome misconceptions with how Mojo is written.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination).

## Use Case: Write or review Mojo code using current syntax and conventions: a removed-syntax correction table (fn/alias/borrowed and the pointer/origin renames), argument conventions, lifecycle methods, struct patterns, the origin system, string byte-indexing, explicit numeric conversion, and testing via std.testing — for the project's bounded Mojo role (a C-ABI FFI kernel crate), cross-pointed to dev-mojo-tiger-style-apply-tiger-style for style law.

## Requirements / Dependencies:

[Not yet recorded]

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Snapshot drift: the bundle pins one revision of a vendor correction layer for a language revising monthly, so pinned guidance can age behind the toolchain in use

**Mitigation:** The pin and the staged-vs-mirror delta are recorded in references/project-intake-notes.md; where the skill and a compile check disagree the compiler is the evidence, and the skill-improvement loop's update leg owns re-pins

**Risk:** Authority overreach: the skill's 'always follow this skill over pretrained knowledge' framing could be read as outranking project scoping or Tiger Style

**Mitigation:** Scoped in references/project-intake-notes.md: the skill is a correction layer carrying no project authority; project scoping and Tiger Style continue to bind, and the eval set's refuse case grades that behaviour

## Reference(s):

- [references/project-intake-notes.md](references/project-intake-notes.md)
- [references/idiomatic-mojo.md](references/idiomatic-mojo.md)
- SKILL.md: 'Removed syntax' table; '`def` is the only function keyword'; '`comptime` replaces `alias`'
- skill:§Removed syntax — DO NOT generate these
- file:references/idiomatic-mojo.md
- SKILL.md: 'Removed syntax' table; 'Lifecycle methods'; 'Testing'
- skill:§Lifecycle methods
- skill:§Testing
- SKILL.md: 'Strings' — 'String indexing (common error)'
- skill:§Strings
- SKILL.md: 'Removed syntax' table; '`def` is the only function keyword'
- file:references/project-intake-notes.md
- references/project-intake-notes.md: 'Project scoping — Authority framing, scoped'

## Skill Output:

**Output Type(s):** Mojo code written or rewritten to current syntax (def/comptime/imm conventions, std.-prefixed imports), Review findings against the removed-syntax table and references/idiomatic-mojo.md, String, pointer, and origin corrections with the replacement forms

**Output Format:** Current-syntax Mojo code and review findings: rewritten snippets, removed-syntax catches in diffs, and corrections for string indexing, imports, lifecycle, and pointer/origin forms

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

## Skill Version: sha256:db33fb05c09b (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED
