---
name: ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types
description: >-
  Author Ghidra data types through fathom: structs, unions, enums, typedefs, pointers, arrays and categories — create, clone, rename, move, delete, field-level struct editing, and applying types at addresses, under the program-DTM resolution rule (GHIDRA-F1). Covers 15 fathom tools with a full section each (call shape, worked example, verification, near-miss neighbours, failure modes): `add_struct_field`, `apply_data_type`, `clone_data_type`, `create_array_type`, `create_data_type_category`, `create_enum`, `create_pointer_type`, `create_struct`, `create_typedef`, `create_union`, `delete_data_type`, `modify_struct_field`, `move_data_type_to_category`, `remove_struct_field`, `rename_data_type`. Use when a Ghidra program needs a struct, union, enum, typedef, pointer or array type created, a type cloned/renamed/moved/deleted, a struct field added, re-typed or removed, a category created, or a program type applied at an address. Trigger keywords: create_struct, create_typedef, create_enum, create_union, add_struct_field, modify_struct_field, apply_data_type, ghidra data types, GHIDRA-F1, data type manager.
---

# Fathom ghidra authoring — data types

> Folded family skill. Coverage is per tool — every tool below carries its
> own full section, and the layer's coverage index maps each tool to
> this skill. Generated from the tools' live schemas (fathom 0.9.9,
> tools/list of 2026-12-19) plus reviewed operator enrichment. Where
> this file and the live server disagree, the live server wins —
> re-derive with `session_info` and a fresh tools/list.

This family writes the program's data type manager: the composite types (struct, union, enum), the derived types (typedef, pointer, array), the categories that organise them, and the field-level edits that evolve a struct after creation. One rule dominates the family on fathom 0.9.9 — GHIDRA-F1: the G2 mutation path resolves type names ONLY against the program's data type manager (byte, dword, the ELF types), while the read/validate path also resolves archive builtins like int. Every create/apply/set in this family therefore has two type vocabularies — the provable one (program types) and the one that validates but rolls back (archive builtins) — and create_typedef carries the kept contract FAIL that proves it. Layout is the second discipline: structs are packed in declaration order in the proven evals, field edits are fit-checked against the existing layout, and removals shift every later offset.

## The workflow — how the family composes

**Verify before you write.** Every mutation in this family is execute-class and default-deny (an `allow_tools` grant is required; without one the refusal is `access_denied`, which is a policy answer, not an argument error). Before any write, read the current state with the read-side siblings (the ghidra read family's signature / variables / documentation censuses, or this family's own read tools where it has them) so the write is aimed at a state you have actually seen. After the write, read back: a mutation is proven by its postconditions string AND by the read-back, never by the call's success alone.
**Transaction discipline.** All of these writes run through the transactional G2 path: applied 1, transaction committed, a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile digests — shape only). Any failed precondition rolls the whole transaction back; a rolled-back call leaves the program exactly as it was and must be re-decided from the failure, not retried blind. Batch forms are ONE transaction: read the envelope's applied count as the outcome — a submitted list is not a result, and a partial reading (some entries applied, some refused) is reported as exactly that, never rounded up to success.
3. **Program types only (GHIDRA-F1).** Build every type expression from program data types — byte, dword, the ELF types, and types this family has already created in the program. An archive builtin (int) validates on the read path and rolls back here with 'unknown data type: int'; create_typedef's archive-builtin eval is the kept FAIL (GHIDRA-F1) that proves the split. When a design calls for int, typedef a program type instead and record the substitution.
4. **Create in dependency order.** Category before move (`create_data_type_category` → `move_data_type_to_category`); base types before derived types that name them; the struct before its field edits. `clone_data_type` before modifying when the original must survive — the field editors edit in place.
5. **Layout discipline.** Read the layout back after every structural act (the read-side struct-layout census): create_struct's postcondition carries the laid-out length ('struct=ProbeStruct:5') while create_union's is name-only — do not import the struct's shape into the union. `modify_struct_field` fit-checks against the existing packed layout (a wider re-type that does not fit rolls back); `remove_struct_field` and `add_struct_field` shift later offsets, so any offset recorded before the edit is stale until re-read.
6. **Rename/move/delete safety.** Census usages before renaming or deleting a type by name: the envelope reports the act, not the blast radius. Renames stale name-citations in your own records; deletes are unreferenced-check-free — the checking is yours, before the call.

## `add_struct_field`

Add a field to a structure (Execute; transactional G2 mutation path)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `field` | string | yes | — |
| `struct` | string | yes | — |
| `target` | string | yes | Path under a configured target root |
| `type` | string | yes | — |

Worked example (from its probe/eval fixtures):

```json
add_struct_field({
  "field": "c",
  "struct": "ProbeStruct",
  "target": "@ref:proof-subject-binary/subject.elf",
  "type": "byte"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Adds field c of type byte to the setup-created ProbeStruct (which already holds a:byte, b:dword). Read the layout back with the read-side struct layout census after adding.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'struct_field=ProbeStruct.c'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'struct_field=ProbeStruct.c' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`modify_struct_field`** — re-types an existing field; adding creates a new field and grows the layout.
- **`remove_struct_field`** — the inverse: removes a field and shifts later offsets.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). add_struct_field 1/1 PASS: the third field added to ProbeStruct commits with 'struct_field=ProbeStruct.c'.

---
## `apply_data_type`

Apply a data type at an address (Execute; transactional G2 mutation path)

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
| `type` | string | yes | — |

Worked example (from its probe/eval fixtures):

```json
apply_data_type({
  "address": "00400000",
  "target": "@ref:proof-subject-binary/subject.elf",
  "type": "byte"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Defines byte data at 00400000 (the ELF header start). The type must name a program data type; archive builtins roll back under GHIDRA-F1.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'data@400000=byte'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'data@400000=byte' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`create_data_type_category / create_struct (this skill)`** — create types in the DTM; this tool APPLIES an existing program type at an address to define data there.
- **`rename_data`** — renames the symbol of data already defined; applying a type is what defines the data in the first place.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.
- GHIDRA-F1 (mutation-path type resolution): type names resolve ONLY against the program's data type manager (byte, dword, the ELF types — the 10 program types). An archive builtin the read path happily validates (e.g. `int`) rolls the transaction back with `artifact_operation_failed` 'unknown data type: int'. Validate first if you like — validation resolving a name does NOT make it creatable on 0.9.9.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). apply_data_type 1/1 PASS: byte applied at the ELF header start commits with 'data@400000=byte'.

---
## `clone_data_type`

Clone a data type under a new name (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `new_name` | string | yes | — |
| `source` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
clone_data_type({
  "new_name": "ProbeTypedefClone",
  "source": "ProbeTypedef",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Clones the setup-created ProbeTypedef under a new name. Clone before modifying when the original must survive — the modify tools edit in place.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'clone=ProbeTypedefClone'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'clone=ProbeTypedefClone' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`rename_data_type`** — renames the original in place; cloning leaves the original untouched under its name and creates the copy.
- **`move_data_type_to_category`** — re-homes the original; cloning duplicates it — the original stays in its category.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). clone_data_type 1/1 PASS: the typedef clone commits under its new name ('clone=ProbeTypedefClone').

---
## `create_array_type`

Create an array data type (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `base_type` | string | yes | — |
| `count` | integer | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
create_array_type({
  "base_type": "byte",
  "count": 4,
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Creates an array of 4 over the program builtin byte. The base type resolves against the program data type manager only (GHIDRA-F1 for archive builtins).

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'array=byte[4]'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'array=byte[4]' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`create_pointer_type`** — creates a pointer over a base type; an array carries a count and a laid-out length, a pointer does not.
- **`create_struct`** — a composite of named fields; an array is a repetition of one base type.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- GHIDRA-F1 (mutation-path type resolution): type names resolve ONLY against the program's data type manager (byte, dword, the ELF types — the 10 program types). An archive builtin the read path happily validates (e.g. `int`) rolls the transaction back with `artifact_operation_failed` 'unknown data type: int'. Validate first if you like — validation resolving a name does NOT make it creatable on 0.9.9.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). create_array_type 1/1 PASS: the 4-byte array over byte commits with 'array=byte[4]'.

---
## `create_data_type_category`

Create a data type category path (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `path` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
create_data_type_category({
  "path": "/ProbeCat",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Creates the category path /ProbeCat in the program's data type manager. Create the category before move_data_type_to_category targets it.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'category=/ProbeCat'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'category=/ProbeCat' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`move_data_type_to_category`** — moves a type INTO a category; the category must be created first — this tool.
- **`create_struct`** — creates a type; a category is the folder types live in, not a type.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). create_data_type_category 1/1 PASS: the category creation commits with 'category=/ProbeCat'.

---
## `create_enum`

Create an enum data type from name/value pairs (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes | — |
| `target` | string | yes | Path under a configured target root |
| `values` | array | yes | — |

Worked example (from its probe/eval fixtures):

```json
create_enum({
  "name": "ProbeEnum",
  "target": "@ref:proof-subject-binary/subject.elf",
  "values": [
    {
      "name": "ZERO",
      "value": 0
    },
    {
      "name": "ONE",
      "value": 1
    }
  ]
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Creates ProbeEnum from the two name/value pairs; the postcondition counts 2 values. Read back with the enum-values census (default 4-byte enum at /ProbeEnum in the suite).

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'enum=ProbeEnum:2'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'enum=ProbeEnum:2' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`get_enum_values (ghidra read family, sibling pass)`** — reads back a created enum's values (the suite proves ZERO=0, ONE=1, length 4 at /ProbeEnum); creation is this tool.
- **`create_struct`** — a layout of fields; an enum is a named value set — different DTM citizens.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). create_enum 1/1 PASS: the two-value enum commits with the value count recorded ('enum=ProbeEnum:2').

---
## `create_pointer_type`

Create a pointer data type (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `base_type` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
create_pointer_type({
  "base_type": "byte",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Creates a pointer type over the program builtin byte. Archive-builtin bases (int *) roll back under GHIDRA-F1 even though the read path validates them.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'pointer=byte *'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'pointer=byte *' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`create_array_type`** — an array over a base type carries count/length; a pointer is a single indirection type.
- **`apply_data_type`** — applies an existing type at an address; this tool creates the pointer type in the DTM first.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- GHIDRA-F1 (mutation-path type resolution): type names resolve ONLY against the program's data type manager (byte, dword, the ELF types — the 10 program types). An archive builtin the read path happily validates (e.g. `int`) rolls the transaction back with `artifact_operation_failed` 'unknown data type: int'. Validate first if you like — validation resolving a name does NOT make it creatable on 0.9.9.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). create_pointer_type 1/1 PASS: the byte pointer commits with 'pointer=byte *'.

---
## `create_struct`

Create a structure from name/type fields (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `fields` | array | yes | — |
| `name` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
create_struct({
  "fields": [
    {
      "name": "a",
      "type": "byte"
    },
    {
      "name": "b",
      "type": "dword"
    }
  ],
  "name": "ProbeStruct",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Creates ProbeStruct from a:byte + b:dword; the laid-out length is 5 bytes and the postcondition records it (':5'). Field types resolve against the program DTM only (GHIDRA-F1).

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'struct=ProbeStruct:5'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'struct=ProbeStruct:5' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`create_union`** — same field list shape, different layout semantics: a union overlaps its fields and its postcondition carries NO length suffix ('union=ProbeUnion' vs 'struct=ProbeStruct:5').
- **`add_struct_field`** — grows an existing struct by one field; creating the struct is this tool.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- GHIDRA-F1 (mutation-path type resolution): type names resolve ONLY against the program's data type manager (byte, dword, the ELF types — the 10 program types). An archive builtin the read path happily validates (e.g. `int`) rolls the transaction back with `artifact_operation_failed` 'unknown data type: int'. Validate first if you like — validation resolving a name does NOT make it creatable on 0.9.9.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). create_struct 1/1 PASS: the two-field struct commits with its laid-out length ('struct=ProbeStruct:5').

---
## `create_typedef`

Create a typedef over a base type (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `base_type` | string | yes | — |
| `name` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
create_typedef({
  "base_type": "byte",
  "name": "ProbeTypedef",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Creates ProbeTypedef over the program builtin byte (PASS). The archive-builtin form is the GHIDRA-F1 contract FAIL — see failure modes and proof.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'typedef=ProbeTypedef'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'typedef=ProbeTypedef' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`clone_data_type`** — clones an existing type under a new name; a typedef creates a new named alias over a base type.
- **`create_pointer_type / create_array_type`** — derived-type constructors over a base; a typedef is a plain alias — and all share the GHIDRA-F1 program-DTM resolution rule.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- GHIDRA-F1 (mutation-path type resolution): type names resolve ONLY against the program's data type manager (byte, dword, the ELF types — the 10 program types). An archive builtin the read path happily validates (e.g. `int`) rolls the transaction back with `artifact_operation_failed` 'unknown data type: int'. Validate first if you like — validation resolving a name does NOT make it creatable on 0.9.9.
- GHIDRA-F1 IS this tool's kept contract FAIL: create_typedef over an archive builtin ('int') rolls back 'unknown data type: int' on 0.9.9 even though the read/validate path resolves int — see the proof field. Program types (byte) are the proven form.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). create_typedef 1/2 PASS with one kept contract FAIL: the program-builtin form ('byte' → ProbeTypedef) PASSes and commits ('typedef=ProbeTypedef'); the archive-builtin form (create_typedef__archive-builtin-int, base_type 'int' → IntTypedef) FAILs deliberately as finding GHIDRA-F1 — the eval encodes the contract (validate_data_type_exists reports 'int' as an existing 4-byte builtin and the validators resolve it, so the typedef should be creatable) and on 0.9.9 the G2 mutation path rolls back with artifact_operation_failed 'unknown data type: int', because it resolves type names only against the program data type manager. The FAIL is kept against the tool until a fathom fix re-baselines it; this skill teaches byte-class program types as the proven form and int-class archive builtins as the known-rolling-back form.

---
## `create_union`

Create a union from name/type fields (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `fields` | array | yes | — |
| `name` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
create_union({
  "fields": [
    {
      "name": "a",
      "type": "byte"
    },
    {
      "name": "b",
      "type": "dword"
    }
  ],
  "name": "ProbeUnion",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Creates ProbeUnion from a:byte + b:dword. The postcondition records the union by name only ('union=ProbeUnion', NO length suffix — unlike create_struct's ':5'); GHIDRA-F2 in the digest is the cured eval defect that once predicted a suffix.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'union=ProbeUnion'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'union=ProbeUnion' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`create_struct`** — fields are laid out sequentially there (postcondition carries the length, ':5'); a union overlaps them and its postcondition is name-only.
- **`modify_struct_field`** — edits a struct field's type; unions are created whole here.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- GHIDRA-F1 (mutation-path type resolution): type names resolve ONLY against the program's data type manager (byte, dword, the ELF types — the 10 program types). An archive builtin the read path happily validates (e.g. `int`) rolls the transaction back with `artifact_operation_failed` 'unknown data type: int'. Validate first if you like — validation resolving a name does NOT make it creatable on 0.9.9.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). create_union 1/1 PASS: the two-field union commits with the name-only postcondition ('union=ProbeUnion').

---
## `delete_data_type`

Delete a program data type (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
delete_data_type({
  "name": "ProbeTypedef",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Deletes the setup-created ProbeTypedef by name. Deleting a type other artefacts reference is the operator's call to check first (xrefs/data census); the envelope reports only the deletion.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'data_type!=deleted:ProbeTypedef'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'data_type!=deleted:ProbeTypedef' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`remove_struct_field`** — removes one field from a struct; this tool removes the whole named type from the DTM.
- **`delete_function`** — deletes a function at an address; types are deleted by NAME, functions by address.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). delete_data_type 1/1 PASS: the setup typedef deleted by name commits with 'data_type!=deleted:ProbeTypedef'.

---
## `modify_struct_field`

Change one structure field's type (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `field` | string | yes | — |
| `new_type` | string | yes | — |
| `struct` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
modify_struct_field({
  "field": "a",
  "new_type": "byte",
  "struct": "ProbeStruct",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Re-types field a to byte in the setup ProbeStruct (a:dword, b:dword) — a change that fits the existing layout. Re-typing to a wider type that does not fit the packed layout rolls back with a fit error (probe2 record: byte->dword at offset 0).

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'struct_field_type=ProbeStruct.a=byte'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'struct_field_type=ProbeStruct.a=byte' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`add_struct_field`** — adds a new field; modifying re-types an existing one — and a wider re-type that does not fit the packed layout rolls back.
- **`remove_struct_field`** — removes the field entirely; modifying keeps it under a new type.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- A re-type to a wider type that does not fit the packed layout rolls back with a fit error (probe2 record: byte->dword at offset 0 of the packed struct). Fit is checked against the EXISTING layout, not against a re-layout you might prefer.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). modify_struct_field 1/1 PASS: the fitting re-type (dword→byte) commits with 'struct_field_type=ProbeStruct.a=byte'.

---
## `move_data_type_to_category`

Move a data type into a category (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `category` | string | yes | — |
| `name` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
move_data_type_to_category({
  "category": "/ProbeCat",
  "name": "ProbeTypedef",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Moves the setup-created ProbeTypedef into the setup-created /ProbeCat category. The category must exist first (create_data_type_category).

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'category_of=ProbeTypedef:/ProbeCat'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'category_of=ProbeTypedef:/ProbeCat' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`rename_data_type`** — changes the type's name; moving changes its category path — the postcondition reads the new category ('category_of=…:/ProbeCat').
- **`create_data_type_category`** — creates the destination; moving into a category that does not exist is not this tool's job to improvise.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). move_data_type_to_category 1/1 PASS: the move into /ProbeCat commits with 'category_of=ProbeTypedef:/ProbeCat'.

---
## `remove_struct_field`

Remove one structure field (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `field` | string | yes | — |
| `struct` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
remove_struct_field({
  "field": "b",
  "struct": "ProbeStruct",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Removes field b from the setup-created ProbeStruct. Removal shifts the layout of everything after the field — read the layout back before trusting offsets recorded earlier.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'struct_field!=ProbeStruct.b'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'struct_field!=ProbeStruct.b' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`delete_data_type`** — deletes a whole type by name; this removes one field and re-lays the struct.
- **`modify_struct_field`** — re-types the field in place; removal deletes it and shifts subsequent offsets.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). remove_struct_field 1/1 PASS: the field removal commits with 'struct_field!=ProbeStruct.b'.

---
## `rename_data_type`

Rename a data type (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes | — |
| `new_name` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
rename_data_type({
  "name": "ProbeTypedef",
  "new_name": "ProbeTypedef2",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Renames the setup-created ProbeTypedef to ProbeTypedef2. References by name elsewhere in your own records go stale — census usages first if the name is load-bearing.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'data_type=ProbeTypedef2'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'data_type=ProbeTypedef2' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`move_data_type_to_category`** — changes category, not name; the postconditions differ ('data_type=ProbeTypedef2' vs 'category_of=…').
- **`clone_data_type`** — creates a copy under a new name and keeps the original; renaming replaces the original's name.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). rename_data_type 1/1 PASS: the typedef rename commits with 'data_type=ProbeTypedef2'.
