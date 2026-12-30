# Skill Card: learning-course-teach

## Description: Teach the user a skill or concept over multiple sessions, project style — hardest problem first, a plain-language opening followed by full mechanism depth with no depth rationed, lessons grounded in primary sources actually opened, retention built by retrieval practice, spacing and interleaving, and progress held in the project goals and memory systems rather than workspace files. Use when the user asks to learn a topic as a course of study, not a one-off question. Named learning-course-teach to sit distinctly beside learning-codebase-teach, which teaches a single codebase.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: MIT

## Use Case: Teach the user a topic as a multi-session course, project style — mission grounded in the goals system, hardest problem first, plain opening with full mechanism depth, primary-source grounding, retention engineered by retrieval practice, spacing and interleaving, and all state held in project systems.

## Requirements / Dependencies:

- The project goals system (the course mission) and memory system (learning state)
- Access to primary sources for the topic, opened in-session
- The project document route when the user wants a durable lesson artefact
- No external services or credentials

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Upstream's zone-of-proximal-development ceiling quietly rations depth for a user who learns hardest-first

**Mitigation:** The inversions are the skill's first section and an eval grades the refusal to ration depth

**Risk:** Course state gets stranded in working-directory files (MISSION.md, learning-records) and lost between sessions

**Mitigation:** SKILL.md re-homes mission and learning state to the goals and memory systems and forbids the cwd files

**Risk:** Lessons cite unopened sources from parametric memory, dressing recall as research

**Mitigation:** The sourcing rule is kept at full strength — citations only to sources opened in the session, graded by an eval

## Reference(s):

- [references/upstream-provenance.md](references/upstream-provenance.md)
- SKILL.md: inversions 1 and 3; 'Mission first'; 'Primary sources, actually opened'
- skill:§The project inversions (read first — they reverse upstream defaults)
- skill:§What is kept, at full strength
- SKILL.md: 'Storage strength over fluency'; 'Feedback loops'
- SKILL.md: inversion 3 (state in project systems); 'Lesson shape' (corrections supersede visibly)
- skill:§Lesson shape
- SKILL.md: inversions 1 and 2 (hardest first; plain opening, full depth)
- SKILL.md: 'Primary sources, actually opened'

## Skill Output:

**Output Type(s):** Multi-session teaching courses on a topic, sequenced hardest-problem-first, Lessons with retrieval/spaced/interleaved practice design, Course state captured in project goals and memory, never in cwd files

**Output Format:** Lessons delivered in the conversation (plain opening, full mechanism depth, primary source named, practice with feedback), with mission state in the goals system and learning state in memory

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

## Skill Version: sha256:c462ed66ac80 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED
