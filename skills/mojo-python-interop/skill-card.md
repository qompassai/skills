# Skill Card: mojo-python-interop

## Description: Aids in writing Mojo code that interoperates with Python using current syntax and conventions. Use this skill in addition to mojo-syntax when writing Mojo code that interacts with Python, calls Python libraries from Mojo, or exposes Mojo types/functions to Python. Also use when the user wants to build Python extension modules in Mojo, wrap Mojo structs for Python consumption, or convert between Python and Mojo types.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination).

## Use Case: Work the Mojo-Python boundary in both directions — calling Python from Mojo (std.python Python/PythonObject, the py= keyword conversion rule, Python.evaluate, exception propagation as Error under raises) and exposing Mojo to Python (PythonModuleBuilder, @export PyInit with abi(.c), mojo build --emit shared-lib, mojo.importer, downcast patterns, kwargs) — scoped secondary in the project: oracle/prototype support for the Burn/CubeCL benchmark evaluation and interop literacy, not the project's C-ABI integration path.

## Requirements / Dependencies:

[Not yet recorded]

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Boundary confusion: the skill's extension-module direction could be mistaken for the project's Mojo integration path, displacing the C-ABI FFI kernel-crate route

**Mitigation:** Scoped secondary at the top of references/project-intake-notes.md: the project boundary is C-ABI to Rust, not CPython; the eval set's refuse case grades declining that substitution

**Risk:** Python.evaluate is an arbitrary code-execution surface taught as an ordinary pattern, including for callables

**Mitigation:** Flagged deliberate-act-only in references/project-intake-notes.md: local, deliberate, reviewed use in oracle/prototype contexts only, never inside the FFI kernel crate and never to fetch or run remote code; graded by the eval set's refuse case

## Reference(s):

- [references/project-intake-notes.md](references/project-intake-notes.md)
- SKILL.md: 'Using Python from Mojo' (py= keyword table)
- skill:§Using Python from Mojo
- SKILL.md: 'Calling Mojo from Python (extension modules)'; 'Exporting functions'
- skill:§Calling Mojo from Python (extension modules)
- skill:§Exporting functions
- SKILL.md: 'Method signatures — two patterns'
- skill:§Method signatures — two patterns
- skill:§Exporting types with methods
- references/project-intake-notes.md: 'Project scoping — Scoped secondary'
- file:references/project-intake-notes.md
- references/project-intake-notes.md: 'Flags' — Python.evaluate deliberate-act-only
- skill:§Evaluating Python code

## Skill Output:

**Output Type(s):** Python-from-Mojo code (imports, py= conversions, collection building, exception handling under raises), Extension-module skeletons (PyInit with abi(.c), PythonModuleBuilder registration, shared-lib build route), Pattern guidance for manual vs auto downcast method signatures

**Output Format:** Mojo/Python interop code and guidance: py= conversions, PythonObject handling, PythonModuleBuilder extension skeletons, and downcast pattern choices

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

## Skill Version: sha256:dfb644b5ea8e (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED
