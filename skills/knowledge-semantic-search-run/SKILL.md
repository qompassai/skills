---
name: knowledge-semantic-search-run
description: "Project-native semantic search over project corpora: find the governing skill (or, later, record) when the asker's words are not the document's words. Per-side indexes under  partitioning — an index is built from one side's corpus only, a query runs against exactly one index, indexes are never merged. Every hit carries a citation (source path + section location). Use when keyword search / muse.skill_search phrasing fails because the user describes the need instead of naming the thing — the paraphrase class, where this route scored 3/3 at rank 1 against rg's 0/3 in the founding spike. Keyword search is NOT broken: on standard questions both routes score identically; reach for this when the vocabulary gap is the problem."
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
txtai itself stays in its the workstation seat as the evaluation bench and is
**never a runtime dependency** here.

## How it works

- **Embedding model:** `sentence-transformers/all-MiniLM-L6-v2`
  (the spike's model ), run from its ONNX export through a
  pinned onnxruntime. The artefact loaded here
  (`onnx/model.onnx`, sha256 `6fd5d72f…`) passed model_gate v1.1
  (the gate ) with verdict PASS before first load; the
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

##  partitioning (architectural, not a filter)

- An index is built from **one side's corpus root only**. The
  builder reads only under the declared root (plus the declared
  planted-control fixture); the manifest records every source path,
  and the validator audits them.
- A query runs against **exactly one index directory**. No tool in
  this skill merges indexes or queries across sides.
- Current index : **custom-skills corpus, SFW/Qompass
  side** (255 skills + planted control = 256 documents), at
  `records/`. The
  NSFW-side corpus is **not indexed**; indexing it is a separate
  per-corpus act with its own frozen questions and user visibility.

## The two surfaces (dual-usability)

**By code** — scripts resolved relative to this SKILL.md. Runtime is
the pinned venv (onnxruntime 1.20.1; `scripts/requirements.txt`):

```sh
V=records/
S=scripts   # this skill's scripts dir

# Query the skills index (one side, cited hits)
$V $S/query_index.py \
  --index records/ \
  --query "how do I make sure my unsaved edits are not thrown away" --k 5

# Rebuild an index from a corpus root (one side only)
$V $S/build_index.py --source ~/custom-skills \
  --out <index-dir> --corpus-name custom-skills --side sfw-qompass \
  --plant-control fixtures/zqx-probe/SKILL.md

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

- Frozen questions + answer key live in `fixtures/questions.json`
  (byte-identical to the spike's, sha256 `3713dcfe…`), written
  before the spike corpus was indexed; the planted control document
  is `fixtures/zqx-probe/SKILL.md` (the `zorblaxian
  quindlefrobnication` skill).
- Pass bars, stated in advance in `scripts/validate_index.py`:
  control at rank 1 (hard gate); paraphrase 3/3 at rank 1; standard
  ≥9/10 at rank 1; all 14 keys in top-5; paraphrase distinctive
  vocabulary mechanically counted 0 in targets (substring AND
  `rg -i -F -c`); cross-side audit clean (manifest paths + probes).
- Skills-corpus result (2026-12-06): **PASS — top-1 14/14, exact
  spike parity** (standard 10/10, paraphrase 3/3, control rank 1);
  11/11 vocabulary checks zero; cross-side audit clean. Results:
  `records/`.
- **Refresh discipline:** the index is a snapshot — the manifest
  pins each source by sha256. Rebuilding against a changed corpus
  (new skills land often) produces a new index that must re-run the
  harness before it replaces the index . A rebuild after
  this skill's own SKILL.md lands adds this skill as a document;
  that is expected, and the frozen questions still apply.

## Follow-on corpora (named, NOT indexed here)

Each needs its own frozen-question set, its own index build, and an
user-visible act: **pass records / memory corpus** ("have we hit
this failure before, and what cured it") and the **the tool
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
(`records/` §8) and the spike's
PROCEED verdict (`records/`).
Pass record: `records/` —
architecture, embedding-route justification, gate evidence,
re-validation results, controls.
