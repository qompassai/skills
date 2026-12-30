# Skill Card: game-motion-add-game-feel-juice

## Description: Add game-feel juice that makes 2D animation feel detailed and alive: the eight cheap techniques — anticipation, overshoot, particles, flash, shake, tumbling debris, hit-stop, warp streaks — layered over existing sprites in the 200 milliseconds around an event. None of them needs new art; they are motion, timing, and particles.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination).

## Lineage

- **Fold (2026-12-19, user ruling 19:19 PT; discharges skill-loop candidate L-B4-4):** four increments from upstream `game-feel` (github.com/gamedev-skills/awesome-gamedev-agent-skills, `skills/disciplines/game-feel/`, clone HEAD `47ad654288b1dfa9056d8109af64e0e337e9e4d9`, Apache-2.0) folded into this bundle, per hatch `~/workspace/skill-batch4-20261219/REVIEW-game-feel.md` (verdict ADAPT-fold-only: the upstream skill duplicates this bundle, which already owned the leading word). No upstream file was copied; the increments are re-expressed in this bundle's own voice and structure.
- **Folded:** (1) single-owner hit-stop with a shared deadline and restore of the pre-hit time scale (SKILL.md inventory item 7; references/techniques.md §7; the Bevy sketch in references/bevy-notes.md brought into the same form); (2) trauma decay on timeline (unscaled) time, with the freeze-off-centre failure named (inventory item 5; techniques.md §5; bevy-notes.md shake note); (3) the three accessibility toggles — shake strength 0–100%, reduce-flash, reduce camera motion — as a shipping requirement, with the WCAG 2.3.1 ceiling of three flashes in any one-second window (new Operating Rule 7, subordinate to the OE-1b fence in Rule 5); (4) the headless invariant checks — exact time-scale restoration under overlapping hits, trauma to zero within 1/decay on timeline time, every tween ending at its rest value, and a scene change mid-effect (techniques.md, "Invariant checks"; Workflow step 5).
- **Reframed, not folded as written:** upstream's final step asks the user to play and report whether the hit reads; here the invariant checks verify restoration only, and whether a moment reads remains the user's eye on a finished-class capture (Workflow step 5). Upstream's tier table (trauma / hit-stop / particle ranges per event size) was not imported: this bundle's own parameter ranges already stand as starting parameters, and the tier numbers are exactly the kind of numeric proxy that must not carry a visual verdict in this project.
- **No-ops, recorded:** none of the four increments was already covered — Rule 3 already routed all shake through one trauma value, but hit-stop had no owner/deadline discipline; §5's decay was written against an unspecified delta; Rule 5 mentioned an accessibility flag only conditionally ("when the game has one") and carried no WCAG number; and verification was capture-and-eye only, with no invariant asserts.

## Use Case: Add game-feel juice to a 2D game's named events — level completes, heavy hits, fanfares — from the eight cheap techniques (squash & stretch, anticipation into overshoot, particle bursts, screen flash, trauma screenshake, tumbling debris, hit-stop, warp streaks) layered over existing sprites, with mechanism detail and parameter ranges in references/techniques.md and Bevy/Rust sketches in references/bevy-notes.md. Folded 2026-12-19: single-owner shared-deadline hit-stop, timeline-time decay, the three accessibility toggles with the WCAG 2.3.1 ceiling, and the headless invariant checks (see the card's Lineage section).

## Requirements / Dependencies:

- None. The skill delivers technique guidance and sketches only and never writes to a game repo (Operating Rule 6); integration into a target repo is a separate authorized task under that repo's own discipline

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** Photosensitivity: the technique inventory documents a fullscreen rapid flash, and the hit-stop pattern historically pairs with a 1-frame flash — rapid luminance flashing is a seizure risk

**Mitigation:** Operating Rule 5 is the OE-1b fence (user safety hold, D-785): the fullscreen flash and the in-hit-stop flash are not standing prescriptions, design-ui-motion-review's OE-1b override is the gate of record, and the beat is carried in non-flash channels instead; Operating Rule 7 adds the WCAG 2.3.1 floor (at most three flashes in any one-second window) for any flashing that is built at all

**Risk:** Feel-by-numbers drift: the skill's parameter ranges (trauma amounts, decay rates, durations) could be mistaken for verdicts — a spec inside the ranges treated as proven good without anyone watching it

**Mitigation:** Workflow step 5 and references/techniques.md ('Invariant checks') state the split explicitly: the headless invariants verify restoration only, and the user's eye on a finished-class capture at phone scale is the verdict of record for whether a moment reads

**Risk:** Accessibility as an afterthought: shake, flash and camera motion ship without player controls, excluding motion- and photosensitive players

**Mitigation:** Operating Rule 7 makes the three toggles a shipping requirement wherever the effects ship, and requires the event to still read through non-motion channels with all three at their most reduced and sound muted

## Reference(s):

- [references/bevy-notes.md](references/bevy-notes.md)
- [references/techniques.md](references/techniques.md)
- SKILL.md: 'Workflow' steps 1-5 and 'Technique inventory'
- skill:§Workflow
- skill:§Technique inventory
- file:evals/files/fanfare-stack/event-spec.md
- SKILL.md: 'Technique inventory' items 5 and 7, and Operating Rules 3 and 5
- file:evals/files/hit-stop-trauma/impact-spec.md
- SKILL.md: 'Workflow' step 1 and Operating Rules 1, 2 and 4
- SKILL.md: Operating Rule 5 (OE-1b fence, D-785) and 'Technique inventory' item 4
- skill:§Operating Rules
- SKILL.md: Operating Rule 6

## Skill Output:

**Output Type(s):** Game-feel technique selections fitted to a named game event, with timing skeleton and parameter ranges, Bevy/Rust implementation sketches (particles, trauma shake, hop, hit-stop, flash quad) for a separate authorized integration task

**Output Format:** Technique guidance: an event-first selection of 2-4 of the eight inventory techniques, a timing skeleton (anticipation -> action 80-150 ms -> overshoot -> settle), parameter ranges from references/techniques.md, and Bevy/Rust sketches from references/bevy-notes.md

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

## Skill Version: sha256:12f111c2fc6f (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

None yet — UNBENCHMARKED
