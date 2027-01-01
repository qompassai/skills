---
name: fleet-census-reconcile
description: "Reconcile a file count against an independent NUL-delimited enumeration before the count is reported: the driver counts a tree itself (filenames as data, never through a shell), takes the harness's count as an integer or from a shell-free command, and returns AGREE (exit 0) or DISAGREE (both counts printed, exit 1). Ships a hostile-name fixture generator (spaces, leading dashes, an embedded newline, a trailing space, unicode, flag-shaped names) that any census harness can be pointed at as a standing control. Zero-dependency Rust, no state. Use when a census or count will carry a verdict — corpus censuses, extraction totals, coverage counts — or when a count looks surprising. Explicitly NOT an MCP tool: no state, no enforcement, no daemon."
compatibility: >
  Requires the bundled zero-dependency Rust binary at scripts/census-reconcile; rebuilding it needs cargo (on hatch at ~/.cargo/bin, builds run with RUSTC_WRAPPER= to bypass the sccache Redis backend) and the pinned rust-toolchain.toml.
metadata:
  domain: research-and-evaluation
---

# Census Reconcile

## Purpose

One job: make a count *reportable*. A count that carries a verdict is
believed only after two mechanically independent enumerations agree.
The driver is the second enumeration: it walks the tree itself,
filenames handled as data end to end, so a name
with spaces, a newline, a leading dash, or trailing whitespace counts
exactly like any other name — the classes of name that shell loops
silently lose.

Born from the spina landing incident (2026-12-08): an ad-hoc shell
loop word-split space-bearing filenames and reported a corpus census
of 246/260 against a true 249/253. The lane caught it by eye because
the number looked wrong; nothing mechanical stood in its way. This
driver is the mechanism that should have: the naive counter's figure
and the driver's figure disagree, and the disagreement — not a
judgement call — is what stops the number.

This is a text-and-trees utility, not a service: it holds no state and
makes no decision a caller could not recompute, so it is a skill —
**explicitly not an MCP tool** (estate skill-first doctrine).

## Workflow

1. **Reconcile the harness's count**, resolved relative to this
   SKILL.md:

   ```sh
   <skill-dir>/scripts/census-reconcile reconcile ROOT --count N
   <skill-dir>/scripts/census-reconcile reconcile ROOT --cmd CMD [ARG ...]
   ```

   `--cmd` runs as an argv list with **no shell**; the last integer on
   its stdout is taken as its count. Output is one line —
   `external=<n> independent=<n> verdict=AGREE|DISAGREE`. Exit codes:
   0 AGREE, 1 DISAGREE, 2 usage/IO error. On DISAGREE, report both
   counts and treat the harness as defective until the gap is
   explained; never average, never pick the prettier number.

2. **Get the driver's own count** when only one enumeration exists so
   far (it then becomes the figure a second tool must match):

   ```sh
   <skill-dir>/scripts/census-reconcile count ROOT
   ```

3. **Point a new census harness at the hostile fixture** before its
   first real run:

   ```sh
   <skill-dir>/scripts/census-reconcile make-fixture DIR
   ```

   This plants the standing control tree (the manifest it prints is
   the ground truth: planted by construction, not counted) and the
   harness must reconcile against it — a harness that undercounts the
   fixture will undercount a corpus with the same names in it.

4. **Run the tests after any edit** to the source:

   ```sh
   cd <skill-dir> && cargo test --release
   ```

   (Toolchain: the crate pins `nightly-2026-10-30` in
   `rust-toolchain.toml`; on hatch, cargo lives at `~/.cargo/bin`
   and builds run with `RUSTC_WRAPPER=` to bypass the sccache
   wrapper. Rebuilds replace `scripts/census-reconcile`.)

   The adversarial half reproduces the incident shape: a
   word-splitting shell counter undercounts the fixture and is flagged
   DISAGREE; a line-based reader that silently drops the
   newline-named file is caught; a wrong external count disagrees; a
   neutered fixture fails its own test.

## Rules

- The count is the number of **non-directory entries** under the root,
  enumerated without following symlinked directories. A harness
  counting a different set (e.g. `find -type f`, which skips symlinks)
  will DISAGREE when the sets differ — that is the driver working:
  the two enumerations must count the same thing before agreement
  means anything. Align the definitions, then reconcile.
- Filenames are data. The driver's own enumeration never passes a
  name through a shell; `--cmd` is executed as argv, never as a shell
  string, so the driver adds no splitting of its own.
- A surprising count is a harness defect until reconciliation proves
  otherwise. DISAGREE is a result, not an inconvenience.

## Duplicate-based removal requires whole-tree SHA-256 (Colony City, 2026-12-15)
> A duplicate verdict that will carry a removal requires per-file SHA-256 over BOTH copies, reconciled (path sets equal, sizes equal, hashes equal, every extra path accounted). CRC32, size, name, and archive-catalogue metadata are leads that may nominate a candidate — never a basis for deletion. Archive contents are verified by stream-decompressing and hashing each entry in place, with per-entry CRC/byte-count self-checks against the catalogue; no extraction to disk is required. Evidence: Colony City 27 Lambda — the prior CRC32-only proof had never read the archive's content bytes (its extraction leg failed and guessed "password?"; the archive was unencrypted); the SHA-256 pass proved 178/178 files identical, 0 mismatches (hatch `~/workspace/colony-city-sha256-verify-20261215/RECORD.md`, seal e860513c…).

## Register reconciliation — variant, canonical-key and merged-state rules (2026-12-19 audit)

The count driver above reconciles *numbers*. This section reconciles
*registers*: two keyed lists of the same works (a register keyed by
`title_key`, a tracker keyed by slug) that disagree because the same
work appears under variant keys. The rules below are the ratified
rules of record from the DISTANCE.tsv ↔ night-school tracker
reconciliation (hatch
`~/workspace/re-completeness-audit-20261219/RECONCILIATION.md` §§3,
5R–7R; Owner ratified §7R's two rules 2026-12-19 18:17 PT and the
merge executed under them the same day).

**Variant definition + umbrella rule.** Two keys are the same work
when one is the other plus a suffix of a named class — archive
suffix (`-zip`/`-rar`/`-7z`), version suffix, language suffix
(`-en`), edition/platform suffix — or a title continuation
(truncated stem vs full title), or a slugification difference
(hyphenation, apostrophe, leading article, dotted vs dashed
version). Generic stems (`hypno`, `hypnosis`, `kimochi`,
`otomi-games`, `luna`, `aura`) are **umbrella rows, never variant
links**: prefix relations through them are recorded as umbrella
relations, never as title pairs. A suffix that is a title numeral
or a distinct-release marker is not a variant suffix — the
Hypnosis App family (`hypnosis-app`, `-app-2`, `-app-2-en`,
`-app-uncensored`) is three works, not one cluster.

**3-tier variant-cluster census.** Build the cluster census in
three tiers, counted separately: (1) **named pairs** — edges named
in record evidence, unioned into components; (2) **systematic
sweep** — suffix stripping over the named classes, slugification
equality, token-prefix relations with suffix-only remainders, and
a token-set Jaccard ≥ 0.5 sweep over pairs not already in a named
component, every candidate adjudicated with its reason logged (the
sweep must first reproduce the tier-1 baseline exactly — that is
what validates the machinery); (3) **flagged class** — pairs the
slug evidence cannot settle under the definition's letter, carried
as a named candidate class and excluded from any merge until
adjudicated pair by pair. Conservative rejects are part of the
census's evidence: numbered volumes, roman-numeral sequels, and
umbrella cross-pairs are rejected with reasons, not silently
dropped.

**Canonical-key rule (ratified).** Where a cluster's pair was
already adjudicated by the T1 pack / DEDUP-MAP-v2, that survivor
stands. Otherwise the survivor is the cluster's
**extraction-of-record key** — the key whose row carries the
cluster's extraction evidence (its intake of record / non-`none`
state) — with holding-alias keys folding into it. Ties break, in
order, to (i) the tracker slug, (ii) the key carrying the more
advanced state, (iii) the fuller (more specific) key. "Tracker
slug survives" is **not** the general rule: 21 of the 23 executed
T1 folds went away from the tracker slug, because the versioned
or opaque extraction key was the artefact of record.

**Merged-state rule (ratified).** The merged row carries the
surviving key's state **unchanged**; the folded keys' states are
preserved verbatim in the merge record and are never silently
replaced by a computed value — no max, no average. Companion, for
free-text capability columns: the survivor's text stands unless
blank, in which case the folded key's text is adopted — blank is
absence, not a competing claim.

**DISTANCE↔tracker agreement mapping.** When the two registers'
state vocabularies differ, the only defensible agreement mapping
is the one the vocabularies support: tracker `complete` ↔
register `complete`; tracker `not started` ↔ register `none`. The
tracker axis has no `partial`/`census` values — its Gap column
carries the finer state instead, so a tracker cell and a register
row that differ only below that mapping's grain are not a
disagreement. Name the mapping before counting agreements; two
numbers that were never counting the same thing do not get
reconciled by averaging them either.

**Worked example (the audit instance, preserved).** DISTANCE.tsv
(987 keys) and the tracker (781 rows) shared 727 exact keys and
disagreed on 253 of them; DISTANCE counted 301 `complete` rows
against the tracker's 70 — the two numbers were never counting
the same thing (extraction-pass state at manifest/re-home grain
vs a holdings index). The 3-tier census found **120 accepted
clusters / 256 keys / 67 state-disagreeing** (tier 1: 104 / 216 /
52; the flagged class, 9 clusters / 24 keys, held out). The
ratified merge folded 136 keys (877 → 741 rows after the 110
non-title keys were retired), every merged row carrying its
survivor's state, folded states preserved verbatim in
`MERGED-KEYS-20261219.md` beside the register; post-edit
verification re-ran the sweep over the merged register and found
zero accepted clusters remaining. The lost original §§5–8 summary
(279 keys / 58 disagreeing) was **not** reproduced by the
reconstruction and is struck as a census of record — the number
that survives is the one the artefacts support. The census
machinery of record is preserved in `references/scripts/`; see
`references/sweep-scripts.md` for why those scripts are one-shots
that a future reconciliation adapts rather than re-runs.

## Port note (2026-12-08)

The driver was originally a stdlib-only Python script
(`scripts/census_reconcile.py`). Under the Owner's everything-in-Rust
ruling (2026-12-08) it was ported to zero-dependency Rust
(`src/`, binary at `scripts/census-reconcile`) and the Python file
removed — only after the Rust build reproduced the Python verdicts
and counts exactly on the hostile fixture and on real corpus trees,
with the full test suite carried over (10/10). Record:
`~/workspace/rust-ports-20261208/RECORD.md`.

## Outputs

- Artefacts: the reconciliation verdict — AGREE (exit 0) or DISAGREE (both counts printed, exit 1) — and, from `make-fixture`, the hostile-name fixture tree a new harness is proven against.
- Homes: the verdict goes to the calling lane's record; the driver holds no state and writes nothing outside a caller-named fixture directory.
- Formats: the driver's printed counts and exit code; fixture names cover spaces, leading dashes, an embedded newline, a trailing space, unicode, and flag-shaped names.
- Verification: two mechanically independent enumerations agree before any count is reported; a count that will carry a removal additionally meets the whole-tree SHA-256 rule above.
- Failure output: DISAGREE with both counts printed — the surprising count is reported as unreconciled, never rounded to the expected figure.

