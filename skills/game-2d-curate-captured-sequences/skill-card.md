# Skill Card: game-2d-curate-captured-sequences

## Description: Curate a captured frame sequence (frames extracted from a video or a rendered pass) into an animation set: thin a dense capture to a named frame count without dropping named keyframes, author an animation as a tileset playback list (tiles-as-frames, repeats allowed), and gate the result on the LOOP-CLOSURE check — the measured first-to-last frame continuity of an intended loop. Emits the selected frames at 1x plus a curation manifest that the sheet assembler consumes. Use when animation material starts as a capture rather than finished frames, when a loop's seam is disputed, or when a tileset's tiles already hold the motion. Trigger keywords: captured sequence, frame thinning, loop closure, loop seam, tiles as frames, playback list, curation manifest, curate-sequence.

This skill is ready for use within the user's project.

## user — the user

### License/Terms of Use: No licence recorded — treated as unrestricted use within the project under the user's no-licence standard (an project posture, not a legal determination).

## Use Case: Give the sprite pipeline the stage it was missing between a capture and sheet assembly — deterministic thinning, tiles-as-frames authoring, and a measured loop-closure gate — so a loop's seam is a number in a manifest, not a playback argument.

## Requirements / Dependencies:

- Python 3 + Pillow (the tool of record, scripts/curate_sequence.py).
- A frozen captured-curation/1 spec; downstream, a frozen sprite-set spec (game-2d-specify-sprite-sets) and the assembler (game-2d-assemble-sprite-sheets).

**Requires API Key or External Credential:** No

**Credential Type(s):** [None identified]

## Known Risks and Mitigations:

**Risk:** A thinned set silently drops a named keyframe, changing the animation's meaning

**Mitigation:** Failure class CC-2: a target count below the mandatory set (endpoints + keyframes) refuses by name; the selection algorithm cannot displace an anchor.

**Risk:** A loop that does not close ships because nobody measured the seam

**Mitigation:** The LOOP-CLOSURE gate (section 4): an intended loop over its spec bar is refused (CC-4) with frames withheld; the reading and the bar are recorded in the manifest.

**Risk:** A pixel-level closure metric is read as a quality verdict

**Mitigation:** SKILL.md section 4 states the metric's limit plainly — semantic discontinuity is invisible to it; keeper judgement stays the user's eye at the keeper gate.

**Risk:** Capture order is inferred from filenames, so the set plays in the wrong order

**Mitigation:** Failure class CC-5: sequence sources declare their order explicitly in the spec; nothing is inferred from the filesystem.

## Reference(s):

- [references/curation-manifest.md](references/curation-manifest.md)
- [references/touch-map.md](references/touch-map.md)
- SKILL.md: sections 3 'Thinning', 4 'The LOOP-CLOSURE gate', 5 'The curation manifest'
- Design of record: hatch ~/workspace/spriteship-candidates-20261227/C1-DESIGN.md

## Skill Output:

**Output Type(s):** Curated frame sets at 1x, curation manifests (selection map, loop-closure reading and verdict), named curation refusals (size drift, impossible thin, index out of range, loop-closure failure, undeclared order)

**Output Format:** frames/frame-NNNN.png at the spec's cell size plus curation-manifest.json (canonical JSON: spec hash, source hashes, selection with keyframe/endpoint flags, loop-closure block, colour-set digests).

## Evaluation Summary:

Gate tests (construction proof): tests/test_curate_sequence.py — 9 unittest cases, all passing 2026-12-27: planted non-looping sequence fails the LOOP-CLOSURE gate (CC-4, frames withheld); planted looping sequence passes at closure_error exactly 0.0; thinning preserves named keyframes and reads closure on the thinned endpoints; tiles-as-frames with repeats; twin-run manifests byte-identical; CC-1/CC-2/CC-3 refusals by name. No graded agent eval run yet — evals/evals.json carries 3 staged cases awaiting the eval loop.

## Skill Version: sha256:f2d2df0e0e8f (content hash of SKILL.md)

## Signature Status: UNSIGNED — no signature is attached. Project skill signing (the skill.oms.sig analogue) waits for the project root ceremony; this card records status only and asserts no signature.

## PHI Handling: none — this skill's procedure handles sprite specifications, frame data and loop measurements for game/visualizer art. It reads and writes no personal health information, and no bundle file contains PHI (STANDARDS §2.6/§2.7; frontmatter `metadata.phi_handling: none`).

## Ethical Considerations: The skill's technique is content-neutral and serves both project orgs; each artefact set carries its own consumer's content label and sets are never mixed across labels. The stage prepares evidence for human (user) judgement and is written to refuse the known failure modes of that handoff — agent-authored quality verdicts, proxy promotion, and class inflation — rather than to automate taste.
