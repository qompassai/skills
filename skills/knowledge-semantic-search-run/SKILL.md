---
name: knowledge-semantic-search-run
description: "Project-native semantic search over project corpora: find the governing skill (or, later, record) when the asker's words are not the document's words. Per-side indexes under Bloch partitioning — an index is built from one side's corpus only, a query runs against exactly one index, indexes are never merged. Every hit carries a citation (source path + section location). This skill only locates the governing document; it never performs the task that document describes. Use when keyword search / muse.skill_search phrasing fails because the user describes the need instead of naming the thing — the paraphrase class, where this route scored 3/3 at rank 1 against rg's 0/3 in the founding spike. Reach for this when the vocabulary gap is the problem."
metadata:
  domain: research-and-evaluation
compatibility: Requires the pinned runtime of record — the pinned venv (onnxruntime 1.20.1, scripts/requirements.txt) and the gated all-MiniLM-L6-v2 ONNX model; indexes are read from their named paths, never rebuilt implicitly.
---

# Semantic Search — project-native, per-side, cited

## Purpose

One job: retrieve the right project document when the query's
vocabulary does not match the document's vocabulary. The founding
evidence is the txtai spike (2026-12-06): over the custom-skills
corpus, semantic and keyword search tied on standard questions
(10/10 each at rank 1), and semantic won the paraphrase class
outright (3/3 vs 0/3 at rank 1 — keyword search missed the top-5
entirely). This skill is the project-native build of that shape:
txtai itself stays in its primo seat as the evaluation bench and is
**never a runtime dependency** here.

## How it works

- **Embedding model:** `sentence-transformers/all-MiniLM-L6-v2`
  (the spike's model of record), run from its ONNX export through a
  pinned onnxruntime. The artefact loaded here
  (`onnx/model.onnx`, sha256 `6fd5d72f…`) passed model_gate v1.1
  (the gate of record) with verdict PASS before first load; the
  safetensors original was gate-PASS in the spike. Any new artefact
  is gated before load, no exceptions.
- **Semantics replicate sentence-transformers from the model repo's
  own configs:** uncased WordPiece tokenization (pure stdlib,
  implemented in `scripts/embedder.py`), max_seq_length 256,
  mean-token pooling, L2 normalization. One document per corpus
  item, full text, no chunking — the spike's corpus definition.
- **Index format** (`index-1`): `manifest.json` (corpus, side,
  source root, per-document source path + sha256, model pin),
  `docs.json` (citation metadata), `embeddings.f32` (float32,
  row order = manifest order). Byte-deterministic for a fixed
  corpus + model: the skills index was built twice and all three
  files compared byte-identical.
- **Citations:** every hit prints its source path and a location —
  the section (heading + line) whose body shares the most content
  words with the query. The locator is lexical and labelled as such;
  the ranking is the embedding score. A hit is checkable by hand in
  one hop.

## Bloch partitioning (architectural, not a filter)

- An index is built from **one side's corpus root only**. The
  builder reads only under the declared root (plus the declared
  planted-control fixture); the manifest records every source path,
  and the validator audits them.
- A query runs against **exactly one index directory**. No tool in
  this skill merges indexes or queries across sides.
- Current index of record: **custom-skills corpus, SFW/Qompass
  side** (255 skills + planted control = 256 documents), at
  `~/workspace/txtai-build-20261206/index/skills-sfw/`. The
  NSFW-side corpus is **not indexed**; indexing it is a separate
  per-corpus act with its own frozen questions and user visibility.

## The two surfaces (dual-usability)

**By code** — scripts resolved relative to this SKILL.md. Runtime is
the pinned venv (onnxruntime 1.20.1; `scripts/requirements.txt`):

```sh
V=~/workspace/txtai-build-20261206/venv/bin/python
S=scripts   # this skill's scripts dir

# Query the skills index (one side, cited hits)
$V $S/query_index.py \
  --index ~/workspace/txtai-build-20261206/index/skills-sfw \
  --query "how do I make sure my unsaved edits are not thrown away" --k 5

# Rebuild an index from a corpus root (one side only)
# (--plant-control must be an ABSOLUTE path: a relative one lands in
# the manifest as-is and crashes the validator's cross-side audit)
$V $S/build_index.py --source ~/workspace/custom-skills \
  --out <index-dir> --corpus-name custom-skills --side sfw-qompass \
  --plant-control ~/workspace/custom-skills/knowledge-semantic-search-run/fixtures/zqx-probe/SKILL.md

# Re-validate an index against the frozen questions (the gate)
$V $S/validate_index.py --index <index-dir> --out results.json
```

**By hand** — read `docs.json` in the index dir (names +
descriptions + source paths) or grep the corpus; the by-hand route
is the keyword route, and it is genuinely fine for standard
questions. This skill exists for the questions where it isn't.

## Re-validation — the load-bearing gate

No corpus is "indexed" until it passes its own re-validation, and
no second corpus gets indexed on the first corpus's evidence.

- Frozen questions + answer key live in `fixtures/questions.json`,
  written before the corpus they gate is indexed. The current set
  was authored fresh for the grown corpus and frozen 2026-12-22
  (sha256 `6119ce70…`; see
  `~/workspace/semantic-index-questionset-20261222/RECORD.md`). It
  supersedes the 2026-12-06 spike set as the frozen set of record:
  the spike original (sha256 `3713dcfe…`) is preserved at
  `~/workspace/txtai-spike-20261206/questions.json`, and the
  2026-12-06 set as re-keyed to post-rename skill ids (sha256
  `9a02f1ee…`, re-keying completed 2026-12-22 — see
  `~/workspace/semantic-index-rebuild-20261222/RECORD.md`) is
  preserved in the 2026-12-22 questionset record directory. The
  planted control document is `fixtures/zqx-probe/SKILL.md` (the
  `zorblaxian quindlefrobnication` skill).
- Pass bars, stated in advance in `scripts/validate_index.py`:
  control at rank 1 (hard gate); paraphrase 3/3 at rank 1; standard
  ≥9/10 at rank 1; all 14 keys in top-5; paraphrase distinctive
  vocabulary mechanically counted 0 in targets (substring AND
  `rg -i -F -c`); cross-side audit clean (manifest paths + probes).
- Skills-corpus result (2026-12-06): **PASS — top-1 14/14, exact
  spike parity** (standard 10/10, paraphrase 3/3, control rank 1);
  11/11 vocabulary checks zero; cross-side audit clean. Results:
  `~/workspace/txtai-build-20261206/evidence/validation-results.json`.
- **Refresh discipline:** the index is a snapshot — the manifest
  pins each source by sha256. Rebuilding against a changed corpus
  (new skills land often) produces a new index that must re-run the
  harness before it replaces the index of record. A rebuild after
  this skill's own SKILL.md lands adds this skill as a document;
  that is expected, and the frozen questions still apply.
  Refresh attempt 2026-12-22: a rebuild over the grown corpus
  (692 documents) cured every stale citation but failed the frozen
  paraphrase bar (1/3 at rank 1; all 14 keys in top-5) and
  therefore did NOT replace the index of record. The staging index
  and its full validation results stand at
  `~/workspace/txtai-build-20261206/index/skills-sfw-staging-20261222/`;
  record: `~/workspace/semantic-index-rebuild-20261222/RECORD.md`.
  Second refresh attempt 2026-12-22: a newly authored frozen
  question set for the grown corpus (sha256 `6119ce70…`) plus a
  rebuild (691 documents) passed standard 10/10 at rank 1, the
  control, vocabulary-absence, and the cross-side audit, but
  failed the paraphrase bar outright (0/3 at rank 1; 13/14 in
  top-5) and therefore did NOT replace the index of record. The
  candidate index and its full validation results stand at
  `~/workspace/txtai-build-20261206/index/skills-sfw-candidate-20261222/`;
  record: `~/workspace/semantic-index-questionset-20261222/RECORD.md`.

## Follow-on corpora (named, NOT indexed here)

Each needs its own frozen-question set, its own index build, and an
user-visible act: **lane records / memory corpus** ("have we hit
this failure before, and what cured it") and the **torori
catalogue** (hybrid SQL-filter + vector; the 83k-row scale is
unproven by the spike and by this build — doc-level embedding at
256 tokens is a skills-corpus answer, not a catalogue answer).

## Known limits

- **Truncation:** documents embed their first 256 word-pieces.
  SKILL.md frontmatter + opening carries the discriminative content
  (the spike and this build both scored 14/14 under the same
  property), but a fact buried at a long document's tail is not in
  its vector. Chunking is a per-corpus design question, not a
  silent change.
- **Build cost:** ~70 s CPU for 256 documents (single-threaded ORT
  + stdlib tokenizer) vs the spike's 11 s batched-torch build.
  Query latency is ~1 s including session load. Fine at this scale;
  revisit if a corpus grows by orders of magnitude.
- **Small-n evidence:** 3 paraphrase questions is a strong signal,
  not a census — the spike's own stated limit, inherited honestly.

## Provenance

Commissioned by the user 2026-12-06 (decision walk 7) under the
repo-review ADAPT-SHAPE-ONLY verdict for neuml/txtai
(`~/workspace/repo-review-20261206/REPORT.md` §8) and the spike's
PROCEED verdict (`~/workspace/txtai-spike-20261206/RECORD.md`).
Lane record: `~/workspace/txtai-build-20261206/RECORD.md` —
architecture, embedding-route justification, gate evidence,
re-validation results, controls.

## Guardrails

- Preconditions: the query runs against exactly one side's index, built from that side's corpus only, and the index has passed its own re-validation gate.
- Forbidden: merging indexes or querying across sides; performing the task a hit's document describes (this skill only locates the governing document); treating txtai or any external bench as a runtime dependency.
- Stop conditions: the index fails re-validation against its frozen questions, or the planted control surfaces wrongly — stop; the index is not of record until its gate passes.
- user-escalation: indexing a new corpus is a separate per-corpus act with its own frozen questions and user visibility.

## Outputs

- Artefacts: the ranked hits for one query against one side's index, each carrying its citation (source path plus section location) and its embedding score; for an index build, the index with its manifest and the re-validation results file.
- Homes: the index of record for the custom-skills corpus is its named index path; results are returned to the asker, never written into the corpus.
- Formats: the scripts' own forms — cited hit lists by code, and docs.json in the index dir for the by-hand route.
- Verification: an index counts as indexed only after validate_index.py passes it against its corpus's frozen questions, planted control included.
- Failure output: the named gate failure or the empty result stated as no governing document found on that side — never a hit borrowed from another side's index.
