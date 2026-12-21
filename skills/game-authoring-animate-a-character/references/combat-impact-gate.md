# Combat impact gate in full

10. **Combat impact (juice_lint J1–J3) — conditional, blocking
    (adopted 2026-11-30, Decision 27).** Applies to any clip or
    strip that declares a `combat-impact-profile/1` block; work
    without the block is untouched by this gate. The instrument
    is `records/`
    (sha256 `99e842bf…` — re-pinned 2026-12-01: the file's J3
    docstring was corrected to the enforced 0.5 px (it previously
    said 2 px, the divergence noted at adoption), changing the
    hash from `b8a19678…`; behaviour unchanged, gate numbers
    reproduced byte-for-byte in build-out pass V2,
    `records/` §2 F-2), run on
    the rendered artefact at its native rate, fixed decode
    160 px wide grayscale, first 30 s. The gate requires exit 0 (PASS); exit 1 (FAIL) blocks
    the submission, and exit 2 (UNVALIDATED — under 10 frames)
    satisfies nothing. The three checks, at the thresholds the
    tool enforces:

    - **J1 hit-stop.** A near-duplicate run is consecutive
      frames whose mean absolute gray diff is < 0.03 (the atlas
      E7 duplicate line). The measured stop length must match
      the profile's declared `hit_stop_frames` within ±1 frame
      (the run is searched from within [impact−2, impact+6]);
      a profile declaring 0 must measure ≤ 1 frame.
    - **J2 flash.** The clip's largest positive frame-to-frame
      mean-luma spike must be ≥ +25 gray levels when the
      profile declares `flash_frames` > 0; when `flash_frames`
      is 0, the spike must be < 25.
    - **J3 shake.** Frame-diff centroid displacement RMS over
      the 0.5 s post-impact window, at the 160 px analysis
      width. Binding only when the profile declares
      `trauma_add` ≥ 0.2; then the RMS must be ≥ 0.5 px@160w.

    Each check is reported by name; any one failing blocks the
    submission, recorded as J1, J2, or J3 — never as a bare
    "juice fail". The run's negative control (a variant render
    with the hold and flash removed) must FAIL in the same
    session; a PASS without its control is UNVERIFIED, not
    PASS. The `combat-impact-profile/1` block itself is
    unchanged by this adoption. Not retroactive: work admitted
    before this adoption (including the four sprite-combat-1
    strips admitted at gate 4 on 2026-11-30) was admitted under
    the advisory regime and stands.
