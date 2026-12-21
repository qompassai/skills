---
name: ai-mcp-mcp-skill-over-mcp-async-annotate-fathom-ghidra
description: >-
  Annotate a Ghidra program through fathom: labels (single and batch), comments of every kind (EOL, plate, decompiler, disassembly; single, batch, and function-wide clear), and bookmarks — with the comment reads that prove what is actually stored. Covers 17 fathom tools with a full section each (call shape, worked example, verification, near-miss neighbours, failure modes): `batch_create_labels`, `batch_delete_labels`, `batch_set_comments`, `clear_function_comments`, `create_label`, `delete_bookmark`, `delete_label`, `get_comment`, `get_plate_comment`, `list_bookmarks`, `rename_data`, `rename_label`, `set_bookmark`, `set_comment`, `set_decompiler_comment`, `set_disassembly_comment`, `set_plate_comment`. Use when a Ghidra program needs labels created, renamed or deleted (singly or in batch), comments set or cleared on any surface, a plate comment read or written, or bookmarks set, listed or deleted through fathom. Trigger keywords: create_label, batch_create_labels, set_comment, set_plate_comment, get_comment, list_bookmarks, set_bookmark, rename_label, ghidra annotation, plate comment, bookmark.
---

# Fathom ghidra annotation — labels, comments, bookmarks

> Folded family skill. Coverage is per tool — every tool below carries its
> own full section, and the layer's coverage index maps each tool to
> this skill. Generated from the tools' live schemas (fathom 0.9.9,
> tools/list of 2026-12-19) plus reviewed operator enrichment. Where
> this file and the live server disagree, the live server wins —
> re-derive with `session_info` and a fresh tools/list.

This family writes the analyst's layer of a Ghidra program: the labels that name addresses, the comments that explain them, and the bookmarks that mark them for return. Three comment surfaces exist and are not interchangeable — listing (disassembly/EOL), plate (the function header), and decompiler — and the family carries both a general typed setter (set_comment with `type`) and kind-pinned siblings that fix the kind in the tool so it cannot be mistyped. The two read tools (get_comment, get_plate_comment) plus list_bookmarks are the family's proof instruments: on a fresh program they return recorded absences (empty lists, total 0), which are the baseline every write is measured against. Symbol discipline matters throughout: rename_label, rename_data and the function renames in the authoring family can all touch names at one address, and they are different names.

## The workflow — how the family composes

**Verify before you write.** Every mutation in this family is execute-class and default-deny (an `allow_tools` grant is required; without one the refusal is `access_denied`, which is a policy answer, not an argument error). Before any write, read the current state with the read-side siblings (the ghidra read family's signature / variables / documentation censuses, or this family's own read tools where it has them) so the write is aimed at a state you have actually seen. After the write, read back: a mutation is proven by its postconditions string AND by the read-back, never by the call's success alone.
**Transaction discipline.** All of these writes run through the transactional G2 path: applied 1, transaction committed, a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile digests — shape only). Any failed precondition rolls the whole transaction back; a rolled-back call leaves the program exactly as it was and must be re-decided from the failure, not retried blind. Batch forms are ONE transaction: read the envelope's applied count as the outcome — a submitted list is not a result, and a partial reading (some entries applied, some refused) is reported as exactly that, never rounded up to success.
3. **Read the baseline first.** `get_comment` / `get_plate_comment` at the address and `list_bookmarks` for the program establish what is stored before you write; on a fresh program the honest baseline is empty. An empty read after a write is a failed write, whatever the write's envelope claimed — and an empty read before it is the control that makes the post-write read meaningful.
4. **Kind discipline for comments.** Choose the surface deliberately: plate for the function header, decompiler for the decompiled view, disassembly/EOL for the listing. Prefer the kind-pinned setters (set_plate_comment, set_decompiler_comment, set_disassembly_comment) over set_comment's `type` argument when the kind is fixed — the pin makes the wrong-surface write unrepresentable.
5. **Batch discipline.** The batch forms are one transaction each: validate entry shapes before submitting (address+name for labels, address+text+type for comments — malformed entries are refused at argument validation, and the address grammar is 1..=16 hex digits, proven by create_label's 'zzzz' refusal), then read `applied` as the outcome and reconcile it against the submitted list entry by entry.
6. **Erase and rename safety.** `clear_function_comments` removes EVERY comment in a function body — census the body's comments first if any carry information; there is no per-kind clear. Renames (rename_label, rename_data) act on symbols via rename_symbol: census which symbol lives at the address before replacing its name, and never rename a label you meant to create fresh.

## `batch_create_labels`

Create labels in one atomic batch (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `labels` | array | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
batch_create_labels({
  "labels": [
    {
      "address": "00401000",
      "name": "batch_label"
    }
  ],
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). The batch form applies its labels in ONE transaction: the single-label case applies 1 and commits. Batch atomicity is the point — read the envelope's applied count, never assume per-entry success from a submitted list.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'label@401000=batch_label'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'label@401000=batch_label' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`create_label`** — the single-label form; the batch form is one transaction over many labels — partial success is read from applied, never assumed.
- **`batch_set_comments`** — the batch form for comments; labels and comments are different annotation kinds with different postconditions.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). batch_create_labels 1/1 PASS: the single-label batch commits in one transaction ('label@401000=batch_label').

---
## `batch_delete_labels`

Delete labels in one atomic batch (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `labels` | array | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
batch_delete_labels({
  "labels": [
    {
      "address": "00401000",
      "name": "probe_label"
    }
  ],
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Deletes the setup-created probe_label via the batch form in one transaction. Entries name address+label pairs; a label that is not at its named address is not some other label to delete.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'label@401000!=deleted'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'label@401000!=deleted' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`delete_label`** — the single-label form; batch deletion is one transaction and its applied count is the record.
- **`batch_create_labels`** — the inverse batch; create/delete entry shapes mirror each other (address+name).

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). batch_delete_labels 1/1 PASS: the setup label deleted via the batch form commits ('label@401000!=deleted').

---
## `batch_set_comments`

Set comments in one atomic batch (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `comments` | array | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
batch_set_comments({
  "comments": [
    {
      "address": "00401000",
      "text": "batch comment",
      "type": "eol"
    }
  ],
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Sets the single EOL comment at 00401000 in one transaction. Entry shape is address+text+type per entry; malformed entries are refused at validation (the tags batch's scalar-'tag' refusal is the proven sibling shape).

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'comment@401000:eol'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'comment@401000:eol' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`set_comment`** — the single-comment form with a type argument; the batch form takes address+text+type per entry in one transaction.
- **`clear_function_comments`** — erases ALL comments in a function body; batch-set writes named comments at named addresses — opposite directions.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). batch_set_comments 1/1 PASS: the single EOL comment set via the batch form commits ('comment@401000:eol').

---
## `clear_function_comments`

Clear every comment inside a function body (Execute; G2)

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
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
clear_function_comments({
  "address": "00401000",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). The setup seeds an EOL comment inside entry's body; clearing removes EVERY comment in the function body. This is a bulk erase — census the comments first (get_comment per address) if any of them carry information.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'comments_cleared@401000'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'comments_cleared@401000' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`delete_label / delete_bookmark`** — delete single annotation kinds by identity; clearing comments is a bulk erase scoped to one function body — census first.
- **`set_comment`** — writes one comment; clearing removes every kind in the body, not one address's one kind.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). clear_function_comments 1/1 PASS: clearing a seeded function body commits with 'comments_cleared@401000'.

---
## `create_label`

Create a label at an address (Execute; G2)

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
| `name` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
create_label({
  "address": "00401000",
  "name": "probe_label",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Creates probe_label at 00401000. The suite's adversarial leg proves the address grammar: 'zzzz' is refused invalid_request at argument validation and no label is created (2/2 evals).

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'label@401000=probe_label'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'label@401000=probe_label' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`batch_create_labels`** — one transaction over many labels; this tool is the single-label form with the same postcondition shape.
- **`rename_label`** — renames an existing primary label; creating makes a new one — renaming a label you meant to create fresh forks the symbol table.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). create_label 2/2 PASS: the label creation commits ('label@401000=probe_label') AND the malformed-address leg is refused invalid_request with nothing created.

---
## `delete_bookmark`

Delete a bookmark at an address (Execute; G2)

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
| `category` | string | yes | — |
| `target` | string | yes | Path under a configured target root |
| `type` | string | no | — |

Worked example (from its probe/eval fixtures):

```json
delete_bookmark({
  "address": "00401000",
  "category": "probe",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Deletes the setup-set probe-category bookmark at 00401000. Address+category identify the bookmark; the optional `type` narrows it further.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'bookmark@401000!=deleted'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'bookmark@401000!=deleted' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`set_bookmark`** — the inverse: sets a bookmark by address+category; deletion needs the same identity pair.
- **`delete_label`** — deletes a label symbol; bookmarks are a separate annotation store with their own census (list_bookmarks).

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). delete_bookmark 1/1 PASS: the setup bookmark deleted by address+category commits ('bookmark@401000!=deleted').

---
## `delete_label`

Delete a label at an address (Execute; G2)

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
| `name` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
delete_label({
  "address": "00401000",
  "name": "probe_label",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Deletes the setup-created probe_label at 00401000 — the single-label form of batch_delete_labels.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'label@401000!=deleted'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'label@401000!=deleted' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`batch_delete_labels`** — the batch form of the same deletion, one transaction.
- **`rename_label`** — renames the label instead of removing it; deletion's postcondition is the negative form ('label@…!=deleted').

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). delete_label 1/1 PASS: the setup label deleted commits with 'label@401000!=deleted'.

---
## `get_comment`

Stored comments at one address, optionally of one type

- Provider: `ghidra` · class: `read` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=true,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `address` | string | yes | — |
| `target` | string | yes | Path under a configured target root |
| `type` | string (enum: eol, plate, post, pre, repeatable) | no | — |

Worked example (from its probe/eval fixtures):

```json
get_comment({
  "address": "00401000",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). A fresh import carries no stored comments at 00401000: the answer is an empty comments list addressed to 00401000 — a recorded absence, not an error. Optional `type` filters to one comment kind.

### Output and verification

A read envelope: the finding(s) for the queried subject plus coverage/matched accounting. On the suite fixture: comments empty at 00401000 on a fresh program.

Verify:
- Check the result against the fixture-scale fact the suite proved: comments empty at 00401000 on a fresh program.
- Carry empty results as recorded states (empty list / matched 0 / total 0), never as errors and never as missing fields.

### Near-miss neighbours — when NOT to use this tool

- **`get_plate_comment`** — pins the plate kind; unfiltered get_comment returns the address's comments across kinds (or one kind with `type`).
- **`set_comment`** — the write side; read first — an empty comments list on a fresh program is the recorded absence this tool proves.

### Failure modes

- A target that does not exist under the configured roots is a whole-call refusal coded `target_unavailable` — no result is fabricated for a program that could not be read (the pack-wide contract, proven on the read side of this suite).
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). get_comment 1/1 PASS: a fresh program returns an empty comments list at 00401000 — a recorded absence, not an error.

---
## `get_plate_comment`

Stored plate comment at an address or a function's entry

- Provider: `ghidra` · class: `read` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=true,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `address` | string | no | — |
| `function` | string | no | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
get_plate_comment({
  "address": "00401000",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). No plate comment is stored at 00401000 on a fresh import. The finding pins type to plate so an empty result is never confused with an all-kinds census (that is get_comment unfiltered). Accepts `function` as an alternative address source in the schema.

### Output and verification

A read envelope: the finding(s) for the queried subject plus coverage/matched accounting. On the suite fixture: comments empty, type pinned to plate.

Verify:
- Check the result against the fixture-scale fact the suite proved: comments empty, type pinned to plate.
- Carry empty results as recorded states (empty list / matched 0 / total 0), never as errors and never as missing fields.

### Near-miss neighbours — when NOT to use this tool

- **`get_comment`** — the general comment read; this tool pins type=plate so its empty result is never an all-kinds statement.
- **`set_plate_comment`** — the write side for the same kind.

### Failure modes

- A target that does not exist under the configured roots is a whole-call refusal coded `target_unavailable` — no result is fabricated for a program that could not be read (the pack-wide contract, proven on the read side of this suite).
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). get_plate_comment 1/1 PASS: a fresh program returns empty comments with type pinned to plate.

---
## `list_bookmarks`

Bookmarks, optionally filtered by type or category (paged)

- Provider: `ghidra` · class: `read` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=true,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `category` | string | no | — |
| `limit` | integer | no | — |
| `offset` | integer | no | — |
| `target` | string | yes | Path under a configured target root |
| `type` | string | no | — |

Worked example (from its probe/eval fixtures):

```json
list_bookmarks({
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). A fresh import carries no bookmarks. Optional category/type filters and limit/offset paging are in the schema; matched/total reporting keeps a page from posing as the whole census.

### Output and verification

A read envelope: the finding(s) for the queried subject plus coverage/matched accounting. On the suite fixture: bookmarks empty, total 0.

Verify:
- Check the result against the fixture-scale fact the suite proved: bookmarks empty, total 0.
- Carry empty results as recorded states (empty list / matched 0 / total 0), never as errors and never as missing fields.

### Near-miss neighbours — when NOT to use this tool

- **`get_comment`** — reads comments at one address; bookmarks are a different store — this census lists them program-wide with category/type filters.
- **`set_bookmark`** — the write side; census before and after a set/delete round to prove the store's state.

### Failure modes

- A target that does not exist under the configured roots is a whole-call refusal coded `target_unavailable` — no result is fabricated for a program that could not be read (the pack-wide contract, proven on the read side of this suite).

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). list_bookmarks 1/1 PASS: a fresh program's bookmark census is empty with total 0.

---
## `rename_data`

Rename the data symbol at an address (Execute; G2)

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
| `new_name` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
rename_data({
  "address": "00401000",
  "new_name": "renamed_data",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Renames the data symbol at 00401000 (op rename_symbol). Distinct from rename_global_variable only in intent (data item vs global symbol); both land on the symbol — census first so you know which name you are replacing.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'symbol@401000=renamed_data'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'symbol@401000=renamed_data' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`rename_global_variable`** — the same rename_symbol op aimed at the global symbol; rename_data aims at the data item. Census decides which name you hold.
- **`apply_data_type`** — defines data at an address by applying a type; renaming presumes the data (and its symbol) already exists.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). rename_data 1/1 PASS: the data symbol rename commits with 'symbol@401000=renamed_data'.

---
## `rename_label`

Rename the primary label at an address (Execute; G2)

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
| `new_name` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
rename_label({
  "address": "00401000",
  "new_name": "renamed_label",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Renames the primary label at 00401000 (the setup-created probe_label) to renamed_label (op rename_symbol).

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'symbol@401000=renamed_label'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'symbol@401000=renamed_label' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`rename_function`** — renames the FUNCTION; a label rename touches the primary label symbol (rename_symbol) — at an address holding both, they are different names.
- **`create_label`** — creates a new label; renaming moves the existing primary label to a new name.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). rename_label 1/1 PASS: the primary label rename commits with 'symbol@401000=renamed_label'.

---
## `set_bookmark`

Set a bookmark at an address (Execute; G2)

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
| `category` | string | yes | — |
| `comment` | string | yes | — |
| `target` | string | yes | Path under a configured target root |
| `type` | string | no | — |

Worked example (from its probe/eval fixtures):

```json
set_bookmark({
  "address": "00401000",
  "category": "probe",
  "comment": "probe bookmark",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Sets a bookmark of category 'probe' with its comment text at 00401000. Bookmarks are the annotator's own markers — category discipline is what makes list_bookmarks filtering useful later.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'bookmark@401000:probe'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'bookmark@401000:probe' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`list_bookmarks`** — the census that proves the bookmark landed and filters by category/type.
- **`set_comment`** — a comment is listing text; a bookmark is a categorised marker with its own store and deletion identity (address+category).

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). set_bookmark 1/1 PASS: the probe-category bookmark set commits with 'bookmark@401000:probe'.

---
## `set_comment`

Set a comment (eol/plate/post/pre/repeatable) at an address (Execute; G2)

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
| `target` | string | yes | Path under a configured target root |
| `text` | string | yes | — |
| `type` | string | no | — |

Worked example (from its probe/eval fixtures):

```json
set_comment({
  "address": "00401000",
  "target": "@ref:proof-subject-binary/subject.elf",
  "text": "probe comment",
  "type": "eol"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Sets an EOL comment at 00401000. `type` selects the comment kind (eol here); the kind-specific siblings (plate/decompiler/disassembly) pin their kind so it cannot be mistyped here.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'comment@401000:eol'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'comment@401000:eol' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`set_plate_comment / set_decompiler_comment / set_disassembly_comment`** — the kind-pinned siblings: each fixes its comment kind in the tool, while this tool takes `type` as an argument. Same set_comment op underneath.
- **`batch_set_comments`** — many comments, one transaction; this tool is one comment per call.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). set_comment 1/1 PASS: the EOL comment set commits with 'comment@401000:eol'.

---
## `set_decompiler_comment`

Set the decompiler (EOL) comment at an address (Execute; G2)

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
| `target` | string | yes | Path under a configured target root |
| `text` | string | yes | — |

Worked example (from its probe/eval fixtures):

```json
set_decompiler_comment({
  "address": "00401000",
  "target": "@ref:proof-subject-binary/subject.elf",
  "text": "probe decompiler comment"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Sets the decompiler comment at 00401000 (a set_comment op with the decompiler kind pinned by the tool, not by a type argument).

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'comment@401000:decompiler'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'comment@401000:decompiler' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`set_comment`** — the general form with a `type` argument; this sibling pins the decompiler kind so it cannot be mistyped.
- **`set_disassembly_comment`** — pins the disassembly (EOL) kind — a different listing surface from the decompiler's.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). set_decompiler_comment 1/1 PASS: the decompiler-kind comment set commits with 'comment@401000:decompiler'.

---
## `set_disassembly_comment`

Set the disassembly (EOL) comment at an address (Execute; G2)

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
| `target` | string | yes | Path under a configured target root |
| `text` | string | yes | — |

Worked example (from its probe/eval fixtures):

```json
set_disassembly_comment({
  "address": "00401000",
  "target": "@ref:proof-subject-binary/subject.elf",
  "text": "probe disassembly comment"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Sets the disassembly (EOL) comment at 00401000 (set_comment op, disassembly kind pinned).

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'comment@401000:disassembly'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'comment@401000:disassembly' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`set_decompiler_comment`** — pins the decompiler kind; disassembly comments live on the listing, decompiler comments on the decompiled view.
- **`set_comment`** — the general typed form of the same op.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). set_disassembly_comment 1/1 PASS: the disassembly-kind comment set commits with 'comment@401000:disassembly'.

---
## `set_plate_comment`

Set the plate comment at an address (Execute; G2)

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
| `target` | string | yes | Path under a configured target root |
| `text` | string | yes | — |

Worked example (from its probe/eval fixtures):

```json
set_plate_comment({
  "address": "00401000",
  "target": "@ref:proof-subject-binary/subject.elf",
  "text": "probe plate comment"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Sets the plate comment at 00401000 (set_comment op, plate kind pinned) — the function-header comment the documentation tools also carry.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'comment@401000:plate'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'comment@401000:plate' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`get_plate_comment`** — the read side that proves the plate landed (and whose fresh-program empty result is the baseline).
- **`set_comment`** — the general form; this sibling pins the plate kind.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). set_plate_comment 1/1 PASS: the plate comment set commits with 'comment@401000:plate'.
