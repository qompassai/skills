# The refine loop — generate → critique → cheapest fix (R1 + R8)

Adopted 2026-12-27 (user ruling, scenario-skills census R1/R8;
clean-room mechanism only — the hosted platform, its billed
`asset_analyze` critic, and its catalogue are not used). This loop
governs any batch generation under this skill (stills or clips) that
will be iterated toward a keeper. It sits beside the Workflow: the
Workflow makes one clip; the loop governs rounds of making many and
fixing them.

## R8 first — output-form-first selection

Before any round, and before picking a model or route member:

1. **Settle the output form.** Name what the deliverable IS (a still,
   a silent clip of N seconds at WxH, a clip with a named motion
   class, an animated mesh, motion-only data) before naming any
   generator. A selection made before the form is settled is void —
   redo it.
2. **Read the schema field's `kind`, never its name.** When a route,
   tool, or member schema offers a field, decide what it accepts from
   its declared type/kind, not from the field's name — identically
   named fields on different members accept different asset types.
   Record the kind you relied on in the round record.

## The loop

1. **Rubric before generation.** Write the rubric first: one line per
   checkable property, each a pass/fail a viewer can decide from the
   artefact (counts, positions, identity features, palette, text) —
   never taste words ("beautiful", "dynamic"). No generation round
   starts without a rubric on record.
2. **Smallest judging-able batch, cheapest tier.** Generate the
   smallest batch the rubric can be judged on, at the cheapest route
   tier that produces judgeable output. Pin seeds/settings; record
   them per item.
3. **Batched critique, fixed verdict shape.** Critique the whole
   batch in one pass, served by a LOCAL critic (rose-served vision
   models or fathom art/media analysis — never a billed analysis
   call). One verdict block per item, exactly:

   ```
   item: <id>
   rubric: <line id> PASS|FAIL — <evidence in the artefact>
   ... (one line per rubric line)
   verdict: KEEP | FIX | REJECT
   fix: <routing-table class, if FIX>
   ```

   A verdict that does not cite rubric lines is not a critique.
4. **Cheapest-fix routing.** Every FAIL routes to the cheapest fix
   class that addresses it — try in this order, take the first that
   fits:
   - **Inpaint / local edit** — the defect is local (a hand, a prop,
     a region): masked inpaint or the primo-local Qwen edit route.
   - **Deterministic pass** — the finish is uniformly off (grade,
     palette, grain): a deterministic tool pass, never a re-roll.
   - **Delta-clause re-run** — the content is wrong: change only the
     prompt clause that names the wrong content and re-run FROM THE
     BASELINE (step 5).
   - **Reference tightening** — identity or style drifted: strengthen
     or narrow the reference pack, not the prompt.
   - **Model swap** — every rubric line fails, or the same line fails
     two rounds running on the same model: change the model/route.
5. **One variable per round; regenerate from baseline.** Each round
   changes exactly one variable (one fix class, one clause, one
   reference, one model). The re-run starts from the approved
   baseline artefact/prompt — NEVER from the last attempt, whose
   defects would compound. Hard cap: 4 rounds per item; an item that
   still fails is REJECT and reported with its verdict history, not
   rolled further.
6. **Round record.** Per round: rubric version, batch settings,
   verdict blocks, fix classes chosen, the one variable changed.
   The record is what makes a keeper reproducible; it rides with
   the deliverable beside the `generation-record/1` block.

## What this replaces

Ad-hoc re-rolling ("change the seed and hope") and prompt stacking.
Hero-review rules and verdict packs still govern FINISHED
candidates; this loop governs the rounds that produce them.
