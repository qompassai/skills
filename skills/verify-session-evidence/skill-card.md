# Skill Card: verify-session-evidence

## Description: The project's verification and calibration standard, built on Lauren Tan's P-Stack verification discipline (pstack v0.15.51): a claim is verified only when an agent runs the real thing on the same surface where the outcome shows up and produces evidence — a recording of the actual session, screenshots, and artefacts — never an assertion. Covers authoring a per-target verification skill (six fixed sections: Launch, Doctor, Drive, Evidence, Cleanup, Helpers, plus a feature map), proving that skill by executing it once end to end, running verification sessions and assembling evidence bundles, the maintain loop (clean / changed / blocked), reproduce-before / reproduce-after, and the reading protocol (mechanical base checks first, sampled human visual verdict on top). Use when verifying any skill, MCP server, tool, or build claim; when calibrating skill quality; or when a lane is asked to "prove it works". Trigger keywords: verify, verification skill, evidence bundle, session recording, calibration, prove it works, P-Stack, poteto.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination). The P-Stack material it adapts is MIT-licensed (Lauren Tan / cursor/plugins); adaptation is credited in references/the-standard.md.

## Use Case: Verify any project claim — a skill's behaviour, an MCP server's surface, a fix, a build — by running the real thing on its real surface and producing an evidence bundle (session recording, poster, screenshots, artefacts, mechanical check results) that a human can sample and rule on visually. Author and maintain per-target verification skills; run the maintain loop; feed failure classes back into the pyramid at the highest rung that works.

## Requirements / Dependencies:

- references/the-standard.md, references/recording-routes.md, references/evidence-bundle.md, references/rollout-689.md and references/divergences.md in this skill
- The P-Stack source of record: github.com/cursor/plugins/tree/main/pstack (v0.15.51) and the project deep-research report at hatch ~/workspace/research_notes/lauren-tan-pstack-verification-process-20261221-1427/report.md
- Recording tooling per surface (references/recording-routes.md): tmux + script(1) + the project session renderer on hatch; Playwright/CDP or Xvfb x11grab where those surfaces live

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** A rendered or re-enacted recording is passed off as a recording of a real session, manufacturing confidence

**Mitigation:** The raw recording (typescript+timing, Playwright video, x11grab file) is preserved in every bundle and the route is named in BUNDLE.md; fabrication is a firing offence under the standard; mechanical base checks assert the recording's byte stream contains the real invocations claimed

**Risk:** Verification theatre — sessions that drive a convenient entry point or a weakened journey and report success

**Mitigation:** Feature maps name every entry point; a journey whose precondition is missing reports failure, never a weakened pass; side effects are verified alongside the visible state; reproduce-before/reproduce-after with the same reproduction for defect work

**Risk:** The human layer becomes the bottleneck the standard exists to remove

**Mitigation:** Mechanical base checks run on every bundle; the human layer samples (failures first) and reads evidence only, never the work product; failure classes are fixed at higher pyramid rungs so the same failure stops reaching the human

## Reference(s):

- [references/the-standard.md](references/the-standard.md)
- [references/recording-routes.md](references/recording-routes.md)
- [references/evidence-bundle.md](references/evidence-bundle.md)
- [references/rollout-689.md](references/rollout-689.md)
- [references/divergences.md](references/divergences.md)

## Skill Output:

**Output Type(s):** Per-target verification skills (six-section SKILL.md + feature map), evidence bundles (session recordings in the project phone spec, posters, screenshots, artefacts, mechanical check results, bundle notes with an user verdict slot), maintain-loop reports with exactly one terminal outcome (clean / changed / blocked), failure-class fix records placed on the pyramid

**Output Format:** Markdown skills and bundle notes; MP4 session recordings (H.264/yuv420p/AAC/+faststart); PNG posters and screenshots; JSON mechanical check results

## Evaluation Summary:

Not yet run under this standard. This skill's own eval set (3 evals) is authored; its first verification is the 12-run pilot of 2026-12-21 (seat: hatch ~/workspace/pstack-verification-20261221/pilot/), which exercises the standard end to end. No benchmark verdict is claimed — under this standard, benchmark-by-assertion is the failure mode the skill exists to replace; the pilot bundles and the user's sampled verdicts are the evidence.

## Skill Version: sha256:fe3e950f8c11 (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing waits for the project root ceremony; this card records status only and asserts no signature.

## Evaluation Agents Used:

- Author: Pax lane (pstack-verification build, 2026-12-21), under user ruling 2026-12-21 06:27 PT
- Pilot performers: 12 blinded session lanes (see the pilot seat index)
