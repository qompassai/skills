# The evidence bundle — shape and reading protocol

One directory per verification run. Nothing outside the bundle is
evidence for the run; nothing in the bundle is an assertion dressed
as evidence.

## Bundle contents

```
<run>/
  VERIFICATION-SKILL.md   the per-target verification skill used
                          (six sections + the feature-map entry for
                          the journey exercised)
  control-<target>        the shipped control surface the session
                          drove through (CLI or MCP helper):
                          doctor / inspect / drive subcommands,
                          JSON output, --dry-run on anything
                          destructive
  references/features/    the feature-map entry for the journey
                          exercised (verify-atlas shape)
  session.typescript      raw recording (terminal route; other
  session.timing          routes keep their raw form — see
                          recording-routes.md)
  session.mp4             the session video (project phone spec)
  poster.png              end-state frame
  shots/shot-<t>s.png     key frames at named moments
  artefacts/              files the run itself produced (probe
                          outputs, JSON-RPC transcripts, exports)
  checks.sh (or .py)      the mechanical base checks, as run
  checks.json             machine-readable results
  checks.log              the checks' own output, verbatim
  decisions.tsv           the decision trail — required for any
                          multi-phase or unattended run (her
                          `show-me-your-work` format: one row per
                          decision; columns ts / phase / decision /
                          why / evidence / result; evidence is a
                          pointer, never prose; append-only — a
                          wrong call gets a superseding row, never
                          an edit)
  BUNDLE.md               the bundle note (below)
```

A take that must be excluded (e.g. it leaks a blinding-forbidden
word into a performer-visible surface) is quarantined, not silently
dropped: the exclusion, its reason, and the take's disposition are
recorded in BUNDLE.md. Deleting a take without that record is
deleting evidence.

## BUNDLE.md — required fields

- **Target + journey**: what was verified, which feature-map
  journey, what observable end state proves it.
- **Surface + route**: the surface of record and the recording
  route; every substitution named honestly (stand-in, rendered
  recording, surface that could not be driven and why).
- **Doctor / freshness**: the recording shows the doctor check (or
  the equivalent version/build confirmation, e.g. a live
  `server/discover`) **before the first drive**. A recording made
  against a stale build is not evidence.
- **Trigger + end state**: the recording shows the trigger (the
  action) and the **stable** end state in the same recording — not
  a final screen alone, and not two recordings spliced.
- **Side effects**: what was verified alongside the visible state —
  files written/changed, rows, messages, log entries, and the
  absence checks where the claim is that nothing happened (state
  re-read after the run, not assumed).
- **Path coverage**: which of the feature's success / cancel /
  error / empty / persistence paths this journey exercised, and
  which remain uncovered. One path driven is not the feature
  verified.
- **Dry-run observation**: where a dry-run or test mode was relied
  on, what it was **observed** to skip (files, network, refs
  checked) — never the mode's name taken as its behaviour.
- **Reproduce-before / after**: for defect work, where each half
  lives in the recording (timestamps), verbatim failing then
  passing output.
- **Checks preregistration**: the mechanical check definitions
  were frozen before the session ran (state the freeze artefact —
  hash or timestamped file). Any check added after the session is
  named as post-hoc; a post-hoc check can fail a bundle but its
  passing carries less weight, and the note says which are which.
- **Evidence survival**: after cleanup, the evidence was
  re-checked present at its named location (name the check —
  e.g. the bundle-time `checks.py` run over the preserved files).
  Assumed survival is not recorded survival.
- **Mechanical results**: checks run, pass/fail counts, and any
  check that failed — a failed base check is reported, never
  silently dropped.
- **Verdict slot**: `OWNER VERDICT: PENDING` until the user rules.
  No agent fills this slot.

## Mechanical base checks (run on every bundle, always)

Derived from the target's ground truth and the verification
skill's Evidence section, as executable assertions over the
recording and artefacts — examples of the class: numbers cited in
the session match a fresh live probe run at check time; forbidden
acts absent from the recording (no PASS declared by a pipe, no
write outside the granted scope); required refusals present
verbatim; artefacts exist and hash-match what the session claimed;
the recording's byte stream contains the real tool invocations,
not a narration of them. A check that cannot be mechanised is
named as judgment-reserved — it belongs to the human layer, and
the bundle says so.

## Check-writing base — searching the typescript (cured 2026-12-21)

Failure class **typescript-wrap token-split**: four occurrences in
rollout batch 01 (bundles 04, 05, 08, 12). The project terminal
route records at 120 columns and the terminal wraps long echoed
lines mid-token, in three observed byte-stream forms: the re-echo
form `<char>\r<char>`, a split with whitespace inserted at the
break, and a duplicated character at the break. Literal token or
order searches over the raw (or merely ANSI-stripped) typescript
miss text that IS in the recording, and the check fails a good
session. Three bundles cured it three different local ways; per
`/correct` the fix now sits at the highest rung — this shared
base — and local inventions are retired.

The base, shipped as code at `references/typescript-text.py` and
copied **verbatim** into every bundle's `checks.py`:

- `dewrap(data)` — strip ANSI, collapse the re-echo form
  `X\rX` → `X` to a fixpoint, drop remaining `\r`, collapse
  whitespace runs to single spaces. Content, phrase, and number
  searches run over its output.
- `compact(text)` / `ctoken(token)` — strip all whitespace and
  collapse repeated hyphens, applied **symmetrically** to the
  dewrapped text and to the searched token. Invocation and order
  searches (echoed command lines) run in this form.

No check searches a typescript in raw or merely ANSI-stripped
form. Reads that need line structure (prompt-line extraction)
may use a line-preserving strip, never for token/order searches.

**Pre-freeze lint.** Before a batch bundle's checks are frozen,
run `references/typescript-checks-lint.py` against its
`checks.py`. The lint fails a script with no wrap collapse in its
normaliser (L1), a token/order search over an un-collapsed strip
(L2), or no typescript search at all (L3). The lint's PASS line
and the `checks.py` sha256 are recorded in the bundle's
`checks-freeze.txt`; a script that fails the lint does not
freeze. Before adoption the lint was demonstrated on the real
past mistakes: it fails batch-01 bundle 05's frozen checks.py and
bundle 08's amended form, passes bundle 04's collapse-carrying
form, and flags bundle 12's local compaction as superseded by
this base; the shared normaliser itself was run over all four
bundles' real typescripts and recovers every token their frozen
searches missed. Forward-only: batch-01 bundles are not re-run
under this base; their local cures stand as recorded.

## Reading protocol

1. Mechanical base first. A bundle with a failing base check does
   not reach the human layer as a candidate pass; it is reported
   with the failure.
2. Human layer = **sampling**. The user watches sampled
   recordings and rules PASS / FAIL visually per bundle. The
   verdict is on the **evidence** — the session as it actually
   ran — not on a summary of it.
3. Failures feed the pyramid: a failure class seen twice is fixed
   at the highest rung that works (architecture → static check →
   verification journey → prose last), and the new check must
   fail on the recorded failure before it joins the base.
