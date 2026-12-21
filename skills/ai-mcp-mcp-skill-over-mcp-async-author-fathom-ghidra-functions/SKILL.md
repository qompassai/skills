---
name: ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-functions
description: >-
  Author functions in a Ghidra program through fathom: create and delete functions, set prototypes and no-return, rename functions/globals/variables, and type parameters, locals and decompiler variables — every write transactional, verified by read-back. Covers 14 fathom tools with a full section each (call shape, worked example, verification, near-miss neighbours, failure modes): `create_function`, `create_function_signature`, `delete_function`, `find_next_undefined_function`, `rename_function`, `rename_function_by_address`, `rename_global_variable`, `rename_variable`, `set_decompiler_variable_type`, `set_function_no_return`, `set_function_prototype`, `set_local_variable_type`, `set_parameter_type`, `validate_function_prototype`. Use when a Ghidra program needs functions created or deleted, a prototype set or validated, a function marked no-return, or functions, globals, parameters, locals or decompiler variables renamed or re-typed through fathom. Trigger keywords: create_function, set_function_prototype, validate_function_prototype, rename_function, rename_variable, set_parameter_type, set_function_no_return, ghidra function authoring, prototype, GHIDRA-F1.
---

# Fathom ghidra authoring — functions, prototypes, variables

> Folded family skill. Coverage is per tool — every tool below carries its
> own full section, and the layer's coverage index maps each tool to
> this skill. Generated from the tools' live schemas (fathom 0.9.9,
> tools/list of 2026-12-19) plus reviewed operator enrichment. Where
> this file and the live server disagree, the live server wins —
> re-derive with `session_info` and a fresh tools/list.

This family writes the function layer of a Ghidra program: what functions exist, what they are called, what their signatures claim, and how their variables are named and typed. The tools split into three shapes: function lifecycle (create/delete, plus the read scout for undefined bytes), signature authoring (set/validate prototype, no-return, signature data types), and name/type editing (renames and the variable typers). Two disciplines govern everything here. First, the variable tools do not address functions by name — they address the function by its entry address, and the variables they edit exist only because a prototype created them, so prototype work precedes variable work. Second, validate_function_prototype is this family's read-side gate and it is NOT a guarantee: the validation path resolves archive builtins (int) that the G2 mutation path cannot commit on 0.9.9 (GHIDRA-F1) — a clean validation of an int-bearing prototype is a true statement about the prototype and a false promise about the set.

## The workflow — how the family composes

**Verify before you write.** Every mutation in this family is execute-class and default-deny (an `allow_tools` grant is required; without one the refusal is `access_denied`, which is a policy answer, not an argument error). Before any write, read the current state with the read-side siblings (the ghidra read family's signature / variables / documentation censuses, or this family's own read tools where it has them) so the write is aimed at a state you have actually seen. After the write, read back: a mutation is proven by its postconditions string AND by the read-back, never by the call's success alone.
**Transaction discipline.** All of these writes run through the transactional G2 path: applied 1, transaction committed, a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile digests — shape only). Any failed precondition rolls the whole transaction back; a rolled-back call leaves the program exactly as it was and must be re-decided from the failure, not retried blind. Batch forms are ONE transaction: read the envelope's applied count as the outcome — a submitted list is not a result, and a partial reading (some entries applied, some refused) is reported as exactly that, never rounded up to success.
3. **Scout before creating.** `find_next_undefined_function` (read) reports where executable bytes remain uncovered; an honest `found: false` on a covered program is a result, not a prompt to invent an address. `create_function` needs an address inside a memory block's initialized bytes — outside any block it rolls back with 'function not created'.
4. **Prototype before variables.** The rename/type variable tools address the function by its entry address (00401000 in the proven evals) and operate on variables a prototype created: the proven sequence is `set_function_prototype` ('byte entry(byte x)') first, then `rename_variable` / `set_parameter_type` (by index) / `set_local_variable_type` / `set_decompiler_variable_type` (by name). On a fresh import the variables census is empty and there is nothing to rename.
5. **Validate, then discount the validation correctly.** Run `validate_function_prototype` before any set — but only program data types (byte, dword, the ELF types) are committable on 0.9.9; archive builtins in the signature roll the set back under GHIDRA-F1 even after a clean validation.
6. **Rename safety.** A rename replaces a name other records may cite: census the function/symbol first (which name lives at the address — function, label and global symbol are different names that can share one address), prefer `rename_function_by_address` when the current name is unknown or untrusted, and read back the postcondition ('function@401000=renamed_entry' form) before building on the new name. `set_function_no_return` is a rename-class commitment too: it changes how every caller is read downstream, so verify the function's exits first.

## `create_function`

Create a function at an address (Execute; G2)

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
create_function({
  "address": "00400100",
  "name": "probe_fn",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). The address must lie inside a memory block's initialized bytes: 00400100 is inside the segment but outside entry's body. An address outside any block (e.g. 00401020, past the block end) rolls back with 'function not created'.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'function_created@400100=probe_fn'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'function_created@400100=probe_fn' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`find_next_undefined_function`** — the read-side scout: it finds uncovered executable bytes worth turning into functions; this tool creates the function once the address is chosen.
- **`delete_function`** — the inverse act on an existing function; creating and deleting are separate transactions with separate postconditions.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.
- An address outside any memory block rolls back with 'function not created' (suite record: 00401020, past the block end) — being inside the file is not enough; the address must be inside a block's initialized bytes.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). create_function 1/1 PASS: a function created at an in-block address commits with 'function_created@400100=probe_fn'.

---
## `create_function_signature`

Create a function-signature data type from a prototype (Execute; G2)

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
| `prototype` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
create_function_signature({
  "name": "ProbeSig",
  "prototype": "byte probe_sig(byte x)",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Creates a function-signature data type from the prototype; every type in the prototype must name a program data type (byte here). Archive builtins hit GHIDRA-F1 — see failure modes.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'signature=ProbeSig'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'signature=ProbeSig' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`set_function_prototype`** — sets a prototype ON an existing function; this tool creates a standalone function-signature data type in the DTM.
- **`create_struct`** — creates a composite data type; a signature type is a callable prototype record, not a layout.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- GHIDRA-F1 (mutation-path type resolution): type names resolve ONLY against the program's data type manager (byte, dword, the ELF types — the 10 program types). An archive builtin the read path happily validates (e.g. `int`) rolls the transaction back with `artifact_operation_failed` 'unknown data type: int'. Validate first if you like — validation resolving a name does NOT make it creatable on 0.9.9.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). create_function_signature 1/1 PASS: a signature data type created from a program-type prototype commits with 'signature=ProbeSig'.

---
## `delete_function`

Delete the function at an address (Execute; G2)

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
delete_function({
  "address": "00400100",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). The suite setup first creates probe_fn at 00400100, then deletes it. Deletion is by address; there is no name form and no undo in the envelope.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'function!=deleted:400100'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'function!=deleted:400100' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`create_function`** — the inverse; deletion removes the function at the address, it does not un-create history — re-creating is a new transaction.
- **`clear_function_comments`** — erases comments inside a function body; the function itself survives. Deleting the function is this tool.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). delete_function 1/1 PASS: a setup-created function deleted by address commits with 'function!=deleted:400100'.

---
## `find_next_undefined_function`

Next instructions (at or after 'start') that no function body covers

- Provider: `ghidra` · class: `read` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=true,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `start` | string | no | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
find_next_undefined_function({
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). On the fixture every executable initialized byte is covered by entry's body, so the honest answer is the negative: found false. The tool reports the negative instead of inventing a candidate. Optional `start` resumes the scan from an address.

### Output and verification

A read envelope: the finding(s) for the queried subject plus coverage/matched accounting. On the suite fixture: found is false, padding_only_gaps_skipped 0.

Verify:
- Check the result against the fixture-scale fact the suite proved: found is false, padding_only_gaps_skipped 0.
- Carry empty results as recorded states (empty list / matched 0 / total 0), never as errors and never as missing fields.

### Near-miss neighbours — when NOT to use this tool

- **`create_function`** — creates a function at a chosen address; this read only reports where undefined bytes remain — pair them: scout, then create.
- **`analyze_function (ghidra read family, sibling pass)`** — summarises an existing function; an undefined region has no function to analyse until one is created.

### Failure modes

- A target that does not exist under the configured roots is a whole-call refusal coded `target_unavailable` — no result is fabricated for a program that could not be read (the pack-wide contract, proven on the read side of this suite).

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). find_next_undefined_function 1/1 PASS: the fully-covered fixture honestly reports found false with 0 padding-only gaps skipped.

---
## `rename_function`

Rename a function by its address (Execute; G2)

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
rename_function({
  "address": "00401000",
  "new_name": "renamed_entry",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Renames the function at the address (entry → renamed_entry). The suite also proves the class gate: without an allow_tools grant the same call is refused access_denied and nothing mutates (2/2 evals).

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'function@401000=renamed_entry'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'function@401000=renamed_entry' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`rename_function_by_address`** — the same rename op addressed purely by address; this form is the named sibling — use the by-address form when the current name is unknown.
- **`rename_label`** — renames the primary label symbol at an address (op rename_symbol); a function rename changes the function's name, not every symbol at the address.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). rename_function 2/2 PASS: the rename commits ('function@401000=renamed_entry') AND the ungranted call is refused access_denied with nothing applied.

---
## `rename_function_by_address`

Rename the function at an address (Execute; G2)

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
rename_function_by_address({
  "address": "00401000",
  "new_name": "renamed_entry",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). The by-address rename form: the same rename_function op as rename_function, addressed purely by address. Use it when the current name is unknown or untrusted; read the function census first if the address itself is in doubt.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'function@401000=renamed_entry'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'function@401000=renamed_entry' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`rename_function`** — the named sibling form of the same op; identical postcondition. Choose by what you hold: an address, or a resolved function.
- **`rename_global_variable`** — renames the global symbol at an address (rename_symbol); the function at that address keeps its name.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). rename_function_by_address 1/1 PASS: the by-address form commits the same rename with the same postcondition.

---
## `rename_global_variable`

Rename the global symbol at an address (Execute; G2)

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
rename_global_variable({
  "address": "00401000",
  "new_name": "renamed_global",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Renames the global symbol at the address (op rename_symbol) — the symbol-table name for data at that address, not a function's local variable (that is rename_variable) and not the data item's own rename path distinction rename_data draws.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'symbol@401000=renamed_global'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'symbol@401000=renamed_global' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`rename_data`** — also a rename_symbol op, aimed at a data item; this tool aims at the global symbol. Census first — both land on symbols and the distinction is intent.
- **`rename_variable`** — renames a parameter/local INSIDE a function (function addressed by entry address); globals live outside any function body.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). rename_global_variable 1/1 PASS: the global symbol rename commits with 'symbol@401000=renamed_global'.

---
## `rename_variable`

Rename a function variable (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `function` | string | yes | — |
| `new_name` | string | yes | — |
| `target` | string | yes | Path under a configured target root |
| `variable` | string | yes | — |

Worked example (from its probe/eval fixtures):

```json
rename_variable({
  "function": "00401000",
  "new_name": "renamed_var",
  "target": "@ref:proof-subject-binary/subject.elf",
  "variable": "x"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). The variable tools address the function by its entry address (00401000), per the handlers' argument parsing. The suite setup first sets entry's prototype to 'byte entry(byte x)' so parameter x exists to rename.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'variable@401000=renamed_var'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'variable@401000=renamed_var' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`set_parameter_type / set_local_variable_type`** — type an existing variable; renaming changes its name only. The variable must exist — the prototype creates it.
- **`rename_global_variable`** — renames a symbol outside any function; variables are scoped to their function and addressed through it.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- The variable must exist before it can be renamed or typed: on a fresh import entry has no parameters or locals (the read-side variables census is empty), so the proven sequence is set_function_prototype first ('byte entry(byte x)' creates x), then this tool. Type names in the proven evals are program data types (byte); archive builtins are not separately proven for this tool — the mutation path's program-DTM resolution (GHIDRA-F1) is the standing warning.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). rename_variable 1/1 PASS: a prototype-created parameter renamed via the entry-address form commits with 'variable@401000=renamed_var'.

---
## `set_decompiler_variable_type`

Set a decompiler variable's type (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `function` | string | yes | — |
| `target` | string | yes | Path under a configured target root |
| `type` | string | yes | — |
| `variable` | string | yes | — |

Worked example (from its probe/eval fixtures):

```json
set_decompiler_variable_type({
  "function": "00401000",
  "target": "@ref:proof-subject-binary/subject.elf",
  "type": "byte",
  "variable": "x"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Types the decompiler-view variable x (op set_variable_type) after the setup prototype gives entry a byte parameter x. The type must name a program data type.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'variable_type@401000=byte'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'variable_type@401000=byte' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`set_local_variable_type`** — the same set_variable_type op through the listing-side entry point; the digest records both landing on 'variable_type@401000=byte'. Pick by which view you are working in, not by expected difference.
- **`set_parameter_type`** — types a parameter BY INDEX; this tool types a variable BY NAME in the decompiler view.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- The variable must exist before it can be renamed or typed: on a fresh import entry has no parameters or locals (the read-side variables census is empty), so the proven sequence is set_function_prototype first ('byte entry(byte x)' creates x), then this tool. Type names in the proven evals are program data types (byte); archive builtins are not separately proven for this tool — the mutation path's program-DTM resolution (GHIDRA-F1) is the standing warning.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). set_decompiler_variable_type 1/1 PASS: the decompiler variable typed byte commits with 'variable_type@401000=byte'.

---
## `set_function_no_return`

Mark a function as no-return (Execute; G2)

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
set_function_no_return({
  "address": "00401000",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Marks the function at 00401000 no-return. This changes downstream decompiler/analysis reading of every caller — verify the function's exits (read-side census first) before setting it.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'no_return@401000'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'no_return@401000' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`set_function_prototype`** — changes the signature text; no-return is a separate function attribute with caller-side analysis consequences, not part of the prototype string set here.
- **`delete_function`** — removes the function outright; no-return keeps it and changes how callers are read.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). set_function_no_return 1/1 PASS: marking entry no-return commits with 'no_return@401000'.

---
## `set_function_prototype`

Set a function's prototype from a C signature (Execute; G2)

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
| `prototype` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
set_function_prototype({
  "address": "00401000",
  "prototype": "byte entry(byte x)",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Sets the prototype from a C signature; every type in it must name a program data type. This is the setup step the variable tools depend on: it creates the parameters they address. Archive builtins in the signature hit GHIDRA-F1.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'prototype@401000=byte entry(byte x)'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'prototype@401000=byte entry(byte x)' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`validate_function_prototype`** — the read-side pre-check for the same signature text — run it first; but remember GHIDRA-F1: validation resolves archive builtins the setter cannot commit.
- **`create_function_signature`** — creates a signature data type in the DTM; this tool sets the prototype on the function itself.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- An address outside the 1..=16 hex-digit grammar is refused at argument validation with `invalid_request` — proven verbatim for create_label ('zzzz') in this suite — and no mutation batch runs.
- GHIDRA-F1 (mutation-path type resolution): type names resolve ONLY against the program's data type manager (byte, dword, the ELF types — the 10 program types). An archive builtin the read path happily validates (e.g. `int`) rolls the transaction back with `artifact_operation_failed` 'unknown data type: int'. Validate first if you like — validation resolving a name does NOT make it creatable on 0.9.9.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). set_function_prototype 1/1 PASS: a program-type prototype set on entry commits verbatim ('prototype@401000=byte entry(byte x)').

---
## `set_local_variable_type`

Set a local variable's type (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `function` | string | yes | — |
| `target` | string | yes | Path under a configured target root |
| `type` | string | yes | — |
| `variable` | string | yes | — |

Worked example (from its probe/eval fixtures):

```json
set_local_variable_type({
  "function": "00401000",
  "target": "@ref:proof-subject-binary/subject.elf",
  "type": "byte",
  "variable": "x"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Types variable x (op set_variable_type; function addressed by 00401000) after the setup prototype creates it. Same op as set_decompiler_variable_type — the two are entry points to one handler, not two mechanisms.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'variable_type@401000=byte'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'variable_type@401000=byte' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`set_decompiler_variable_type`** — the same set_variable_type op via the decompiler view; identical postcondition in the suite.
- **`set_parameter_type`** — types by parameter index rather than by variable name.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- The variable must exist before it can be renamed or typed: on a fresh import entry has no parameters or locals (the read-side variables census is empty), so the proven sequence is set_function_prototype first ('byte entry(byte x)' creates x), then this tool. Type names in the proven evals are program data types (byte); archive builtins are not separately proven for this tool — the mutation path's program-DTM resolution (GHIDRA-F1) is the standing warning.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). set_local_variable_type 1/1 PASS: the variable typed byte commits with 'variable_type@401000=byte'.

---
## `set_parameter_type`

Set one parameter's type by index (Execute; G2)

- Provider: `ghidra` · class: `execute` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=false,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `function` | string | yes | — |
| `index` | integer | yes | — |
| `target` | string | yes | Path under a configured target root |
| `type` | string | yes | — |

Worked example (from its probe/eval fixtures):

```json
set_parameter_type({
  "function": "00401000",
  "index": 0,
  "target": "@ref:proof-subject-binary/subject.elf",
  "type": "byte"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). Types the parameter at index 0 (after the setup prototype creates it). Index-addressed: confirm the parameter order from the read-side signature/variables census before typing by index.

### Output and verification

The transactional G2 mutation envelope: `applied`, the transaction state (committed), a postconditions finding verifying the recorded effect, and project_hash_before/after (volatile project digests — FORMAT D2 shape-safe; compare shape, never values). On success the postconditions verify 'parameter@401000[0]=byte'.

Verify:
- Read the envelope, not the call: applied must be 1, the transaction committed, and the postconditions string must read 'parameter@401000[0]=byte' — anything else is a rollback, whatever the prose says.
- Re-read with the cluster's read-side sibling after the write (signature/variables census for functions, layout/enum census for types, get_comment/list_bookmarks for annotations, get_function_tags/list_function_tags for tags, get_xrefs_* for references): the write is proven by the read-back, not by the envelope alone.

### Near-miss neighbours — when NOT to use this tool

- **`set_local_variable_type`** — types by variable name; this tool types by index — confirm the order from the variables census before indexing.
- **`validate_function_prototype`** — validates a whole prototype string; it does not re-type one parameter of an existing function.

### Failure modes

- Execute-class and default-deny: with no `allow_tools` grant the call is refused `access_denied` naming the default-deny rule and nothing mutates — proven verbatim for rename_function in this suite; the class rule is uniform across the ghidra mutation tools. Do not read the denial as an argument error.
- Any failed precondition rolls the whole transaction back: the envelope reports the failure and the program is left as it was — a partial write is never the outcome, and a rolled-back call must be re-decided, not retried blind.
- The variable must exist before it can be renamed or typed: on a fresh import entry has no parameters or locals (the read-side variables census is empty), so the proven sequence is set_function_prototype first ('byte entry(byte x)' creates x), then this tool. Type names in the proven evals are program data types (byte); archive builtins are not separately proven for this tool — the mutation path's program-DTM resolution (GHIDRA-F1) is the standing warning.

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). set_parameter_type 1/1 PASS: parameter index 0 typed byte commits with 'parameter@401000[0]=byte'.

---
## `validate_function_prototype`

Whether a C prototype's return and parameter types resolve in the program

- Provider: `ghidra` · class: `read` ·
  profile packs: `ghidra` (and `full`)
- Annotations: readOnlyHint=true,
  destructiveHint=false,
  openWorldHint=false — hints, not
  guarantees; the failure modes below are the contract.

### Call

| Argument | Type | Required | Description |
|---|---|---|---|
| `prototype` | string | yes | — |
| `target` | string | yes | Path under a configured target root |

Worked example (from its probe/eval fixtures):

```json
validate_function_prototype({
  "prototype": "int f(int x)",
  "target": "@ref:proof-subject-binary/subject.elf"
})
```

Suite call args (fathom eval suite ghidra.json, RUN 2026-12-19; the @ref target is the suite's proof-subject-binary fixture — a hand-crafted minimal ELF64, entry at 00401000). The read-side gate for the whole cluster: 'int f(int x)' validates cleanly because the validation path resolves archive builtins (int) — the exact resolution the G2 mutation path lacks (GHIDRA-F1). A clean validate does NOT guarantee set_function_prototype will commit for archive-builtin types.

### Output and verification

A read envelope: the finding(s) for the queried subject plus coverage/matched accounting. On the suite fixture: valid true, zero problems, not variadic.

Verify:
- Check the result against the fixture-scale fact the suite proved: valid true, zero problems, not variadic.
- Carry empty results as recorded states (empty list / matched 0 / total 0), never as errors and never as missing fields.

### Near-miss neighbours — when NOT to use this tool

- **`set_function_prototype`** — the write this read gates. Validation is necessary, not sufficient: GHIDRA-F1 means an archive-builtin-clean validation can still roll back at set time.
- **`get_type_size (ghidra read family, sibling pass)`** — sizes one type expression; this tool validates a whole prototype — return type, parameters, variadic shape.

### Failure modes

- A target that does not exist under the configured roots is a whole-call refusal coded `target_unavailable` — no result is fabricated for a program that could not be read (the pack-wide contract, proven on the read side of this suite).

### Proof

Proof: fathom eval suite ghidra.json (fathom-evals/1.1), RUN 2026-12-19 against fathom 0.9.9 — 135 PASS / 1 FAIL (GHIDRA-F1) (the workstation mirror `evals/suites/ghidra.json`, branch `main`; results `evals/results/2026-12-19-0.9.9-ghidra.json`). validate_function_prototype 1/1 PASS: 'int f(int x)' validates clean: valid true, zero problems, both parts resolving to the builtin int.
