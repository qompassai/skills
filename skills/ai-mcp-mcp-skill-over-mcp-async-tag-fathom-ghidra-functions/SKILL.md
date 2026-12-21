---
name: ai-mcp-mcp-skill-over-mcp-async-tag-fathom-ghidra-functions
description: >-
  Work Ghidra function tags through fathom: define tags, apply and remove them per function or in batch, comment tag definitions, and query both directions — a function's tags, and the functions carrying a tag. Covers 9 fathom tools with a full section each (call shape, worked example, verification, near-miss neighbours, failure modes): `add_function_tag`, `batch_add_function_tags`, `batch_remove_function_tags`, `create_function_tag`, `get_function_tags`, `list_function_tags`, `remove_function_tag`, `search_functions_by_tag`, `set_function_tag_comment`. Use when functions in a Ghidra program need tagging or untagging, a tag must be defined or commented, the tags on a function must be read, or the functions carrying a tag must be found through fathom. Trigger keywords: create_function_tag, add_function_tag, batch_add_function_tags, search_functions_by_tag, get_function_tags, list_function_tags, ghidra function tags.
---

# Fathom ghidra tagging — function tags

> Folded family skill. Coverage is per tool — every tool below carries its
> own full section, and the layer's coverage index maps each tool to
> this skill. Generated from the tools' live schemas (fathom 0.9.9,
> tools/list of 2026-12-19) plus reviewed operator enrichment. Where
> this file and the live server disagree, the live server wins —
> re-derive with `session_info` and a fresh tools/list.

Function tags are this family's one citizen, seen from four sides: definition (create_function_tag, set_function_tag_comment), application (add_function_tag, remove_function_tag, and the batch pair), and the two read directions (get_function_tags from a function to its tags; list_function_tags for the defined roster; search_functions_by_tag from a tag to its functions). The definition/application distinction is the family's spine: a tag can be defined and applied nowhere, applied and later removed while its definition survives, and commented at the definition level where the comment travels with the tag rather than sitting on any one function. Search is exact and case-sensitive — a near-spelling is a different tag with an honestly empty result.

## The workflow — how the family composes

**Verify before you write.** Every mutation in this family is execute-class and default-deny (an `allow_tools` grant is required; without one the refusal is `access_denied`, which is a policy answer, not an argument error). Before any write, read the current state with the read-side siblings (the ghidra read family's signature / variables / documentation censuses, or this family's own read tools where it has them) so the write is aimed at a state you have actually seen. After the write, read back: a mutation is proven by its postconditions string AND by the read-back, never by the call's success alone.
**Transaction discipline.** All of these writes run through the transactional G2 path: applied 1, transaction committed, a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile digests — shape only). Any failed precondition rolls the whole transaction back; a rolled-back call leaves the program exactly as it was and must be re-decided from the failure, not retried blind. Batch forms are ONE transaction: read the envelope's applied count as the outcome — a submitted list is not a result, and a partial reading (some entries applied, some refused) is reported as exactly that, never rounded up to success.
3. **Define before applying.** Every proven sequence creates the tag first (`create_function_tag`; the comment can ride along in the schema or be set after with `set_function_tag_comment`), then applies it. Applying an undefined tag is not a definition shortcut — if the application rolls back, check the roster with `list_function_tags` before re-deciding.
4. **Batch shape discipline.** Batch entries carry a 'tags' ARRAY per address; a scalar 'tag' is refused at argument validation with invalid_request ('each entry needs a tags array') before any mutation — the suite's adversarial leg. Read the batch envelope's applied count against the submitted entries; a batch is one transaction, not a loop of singles.
5. **Removal is application-level.** `remove_function_tag` / `batch_remove_function_tags` strip the tag from functions; the definition survives (`list_function_tags` still shows it) — do not report a removal as deleting the tag, and do not re-create a tag that merely has no applications.
6. **Verify in both directions.** After applying: `get_function_tags` on the function AND `search_functions_by_tag` for the tag must agree (the suite proves matched 1 = entry for probe_tag). Exact, case-sensitive matching means a search miss after an apply is evidence of a spelling divergence, not of a fuzzy-search failure.

## `add_function_tag`

Add a tag to a function (Execute; transactional G2 mutation path)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `address` | string | yes | — |
| `tag` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
add_function_tag({
  "address": "00401000",
  "tag": "probe_tag",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Applies the setup-created probe_tag to the function at 00401000. The tag must exist first (create_function_tag) — applying is a separate act from defining.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'tag@401000=probe_tag'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'tag@401000=probe_tag' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`create_function_tag`** — DEFINES a tag; this tool APPLIES an existing tag to one function. Applying an undefined tag is not a definition.
- **`batch_add_function_tags`** — the batch application form (entries with 'tags' arrays); this is the single address+tag form.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). add_function_tag 1/1 PASS: the setup tag applied to entry commits with 'tag@401000=probe_tag'.

---
## `batch_add_function_tags`

Add tags to functions in one atomic batch (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `entries` | array | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
batch_add_function_tags({
  "entries": [
    {
      "address": "00401000",
      "tags": [
        "probe_tag"
      ]
    }
  ],
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Entries carry a 'tags' ARRAY per address. The suite's adversarial leg proves the shape gate: a scalar 'tag' instead of 'tags' is refused invalid_request ('each entry needs a tags array') before any mutation (2/2 evals).

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'tag@401000=probe_tag'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'tag@401000=probe_tag' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`add_function_tag`** — the single-application form; the batch form's entries each carry a 'tags' array — a scalar 'tag' is refused at validation (proven).
- **`batch_remove_function_tags`** — the inverse batch with the same entry shape.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). batch_add_function_tags 2/2 PASS: the batch application commits ('tag@401000=probe_tag') AND the scalar-'tag' entry shape is refused invalid_request before any mutation.

---
## `batch_remove_function_tags`

Remove function tags in one atomic batch (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `entries` | array | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
batch_remove_function_tags({
  "entries": [
    {
      "address": "00401000",
      "tags": [
        "probe_tag"
      ]
    }
  ],
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). With probe_tag created and applied by the setup, the batch removal strips it from entry atomically — same entries shape ('tags' array per address) as the add form.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'tag@401000!=removed'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'tag@401000!=removed' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`remove_function_tag`** — the single-removal form (address+tag); batch removal is one transaction over entries.
- **`batch_add_function_tags`** — the inverse; same entries shape, opposite postcondition ('tag@…!=removed').

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). batch_remove_function_tags 1/1 PASS: the batch removal commits with 'tag@401000!=removed'.

---
## `create_function_tag`

Create a function tag, optionally with a comment (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `comment` | string | no | — |
| `name` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
create_function_tag({
  "name": "probe_tag",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Defines the tag probe_tag in the program. Definition precedes application: add_function_tag and the batch forms consume tags this tool (or a prior session) defined. Optional `comment` in the schema sets the tag's comment at creation.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'function_tag=probe_tag'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'function_tag=probe_tag' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`add_function_tag`** — applies a defined tag to a function; definition (this tool) precedes application in every proven sequence.
- **`set_function_tag_comment`** — comments the tag DEFINITION; creating can also take `comment` in the schema — the standalone tool edits it afterwards.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). create_function_tag 1/1 PASS: the tag definition commits with 'function_tag=probe_tag'.

---
## `get_function_tags`

Function tags applied to one function

- Provider: `ghidra` · class: `read` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=true,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `function` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
get_function_tags({
  "function": "entry",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). No function tags are applied to entry on a fresh import: tags is an empty list, addressed to 00401000. The read-side check before add/remove: an empty list is a recorded state, not a missing function.

### Output and verification

A read envelope: the finding(s) for the queried subject plus coverage/matched accounting. On the suite fixture: tags empty for the resolved function at 00401000.

Verify:
- Check the result against the fixture-scale fact the suite proved: tags empty for the resolved function at 00401000.
- Carry empty results as recorded states (empty list / matched 0 / total 0), never as errors and never as missing fields.

### Near-miss neighbours — when NOT to use this tool

- **`list_function_tags`** — the program-wide census of DEFINED tags; this tool reads the tags APPLIED to one function — a tag can be defined and applied nowhere.
- **`search_functions_by_tag`** — the inverse query: from a tag to its functions; this tool goes from a function to its tags.

### Failure modes

- A target that does not exist under the configured roots is a whole-call refusal coded `target_unavailable` — no result is fabricated for a program that could not be read (the pack-wide contract, proven on the read side of this suite).

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). get_function_tags 1/1 PASS: a fresh program returns an empty tags list for entry at 00401000.

---
## `list_function_tags`

Function tags defined in the program, with use counts (paged)

- Provider: `ghidra` · class: `read` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=true,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | no | — |
| `offset` | integer | no | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
list_function_tags({
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). No function tags are defined in the fresh program. limit/offset paging is in the schema; total reports the whole defined set, not the page.

### Output and verification

A read envelope: the finding(s) for the queried subject plus coverage/matched accounting. On the suite fixture: tags empty, total 0.

Verify:
- Check the result against the fixture-scale fact the suite proved: tags empty, total 0.
- Carry empty results as recorded states (empty list / matched 0 / total 0), never as errors and never as missing fields.

### Near-miss neighbours — when NOT to use this tool

- **`get_function_tags`** — per-function applied tags; this census is the defined-tag roster with total.
- **`list_bookmarks`** — a different annotation store (bookmarks), program-wide like this census but not interchangeable.

### Failure modes

- A target that does not exist under the configured roots is a whole-call refusal coded `target_unavailable` — no result is fabricated for a program that could not be read (the pack-wide contract, proven on the read side of this suite).

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). list_function_tags 1/1 PASS: a fresh program's defined-tag census is empty with total 0.

---
## `remove_function_tag`

Remove a tag from a function (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `address` | string | yes | — |
| `tag` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
remove_function_tag({
  "address": "00401000",
  "tag": "probe_tag",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). With probe_tag created and applied by the setup, removing strips it from the function at 00401000 — the tag definition survives (that is the census distinction: list_function_tags still shows it); only the application is removed.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'tag@401000!=removed'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'tag@401000!=removed' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`delete_data_type / delete_label`** — deletion-class tools for other stores; removing a tag APPLICATION deletes neither the tag definition nor the function — list_function_tags still shows the tag.
- **`batch_remove_function_tags`** — the batch form of the same removal.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). remove_function_tag 1/1 PASS: the application removal commits with 'tag@401000!=removed' (the definition survives).

---
## `search_functions_by_tag`

Functions carrying one tag (exact, case-sensitive; paged)

- Provider: `ghidra` · class: `read` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=true,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `limit` | integer | no | — |
| `offset` | integer | no | — |
| `tag` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
search_functions_by_tag({
  "tag": "probe_tag",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). After the setup creates probe_tag and applies it to entry, an EXACT, case-sensitive tag search returns exactly that function. A near-spelling is a different tag and an honest empty result, not a fuzzy match.

### Output and verification

A read envelope: the finding(s) for the queried subject plus coverage/matched accounting. On the suite fixture: matched 1 — entry at 00401000.

Verify:
- Check the result against the fixture-scale fact the suite proved: matched 1 — entry at 00401000.
- Carry empty results as recorded states (empty list / matched 0 / total 0), never as errors and never as missing fields.

### Near-miss neighbours — when NOT to use this tool

- **`get_function_tags`** — from function to tags; search goes from an EXACT case-sensitive tag to functions — a near-spelling honestly matches nothing.
- **`list_function_tags`** — lists defined tags; search lists the functions carrying one tag.

### Failure modes

- A target that does not exist under the configured roots is a whole-call refusal coded `target_unavailable` — no result is fabricated for a program that could not be read (the pack-wide contract, proven on the read side of this suite).

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). search_functions_by_tag 1/1 PASS: the exact case-sensitive search finds exactly the one tagged function (matched 1, entry).

---
## `set_function_tag_comment`

Set a function tag's comment (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `comment` | string | yes | — |
| `tag` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
set_function_tag_comment({
  "comment": "tag comment",
  "tag": "probe_tag",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Sets the comment on the setup-created probe_tag itself (the tag definition), not on any function carrying it.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'function_tag_comment=probe_tag'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'function_tag_comment=probe_tag' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`create_function_tag`** — can set `comment` at definition time in the schema; this tool edits the comment on an existing tag.
- **`set_comment`** — comments an ADDRESS in the listing; a tag comment lives on the tag definition and travels with it.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). set_function_tag_comment 1/1 PASS: the tag-definition comment set commits with 'function_tag_comment=probe_tag'.
