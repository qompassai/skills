---
name: ai-mcp-mcp-skill-over-mcp-async-tag-fathom-ghidra-functions
description: >-
  Work Ghidra function tags through fathom: define tags, apply and remove them per function or in batch, comment tag definitions, and query both directions — a function's tags, and the functions carrying a tag. Covers 9 fathom tools with a full section each (call shape, worked example, verification, near-miss neighbours, failure modes): `add_function_tag`, `batch_add_function_tags`, `batch_remove_function_tags`, `create_function_tag`, `get_function_tags`, `list_function_tags`, `remove_function_tag`, `search_functions_by_tag`, `set_function_tag_comment`. Use when functions in a Ghidra program need tagging or untagging, a tag must be defined or commented, the tags on a function must be read, or the functions carrying a tag must be found through fathom. Trigger keywords: create_function_tag, add_function_tag, batch_add_function_tags, search_functions_by_tag, get_function_tags, list_function_tags, ghidra function tags.
---

# Fathom ghidra tagging — function tags

> Folded family skill. Coverage is per tool — every tool below carries a
> one-line summary, and its full section (call shape, worked example,
> verification, near-miss neighbours, failure modes, proof) lives in
> `references/tool-catalogue.md`; the layer's coverage index maps each
> tool to this skill. Generated from the tools' live schemas (fathom 0.9.9,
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

## Tool catalogue — one line per tool

The full per-tool sections live in `references/tool-catalogue.md`, in the order below: call shape, worked example, output and verification, near-miss neighbours, failure modes, and proof for every tool. The one-line summaries below are the routing index; the catalogue sections are the contract.

Names the catalogue sections use that this index does not otherwise repeat — error codes, argument and field names, and near-miss neighbour tools: `list_bookmarks`, `set_comment`, `target_unavailable`.

## `add_function_tag`

Add a tag to a function (Execute; transactional G2 mutation path) Full section: `references/tool-catalogue.md`.

---
## `batch_add_function_tags`

Add tags to functions in one atomic batch (Execute; G2) Full section: `references/tool-catalogue.md`.

---
## `batch_remove_function_tags`

Remove function tags in one atomic batch (Execute; G2) Full section: `references/tool-catalogue.md`.

---
## `create_function_tag`

Create a function tag, optionally with a comment (Execute; G2) Full section: `references/tool-catalogue.md`.

---
## `get_function_tags`

Function tags applied to one function Full section: `references/tool-catalogue.md`.

---
## `list_function_tags`

Function tags defined in the program, with use counts (paged) Full section: `references/tool-catalogue.md`.

---
## `remove_function_tag`

Remove a tag from a function (Execute; G2) Full section: `references/tool-catalogue.md`.

---
## `search_functions_by_tag`

Functions carrying one tag (exact, case-sensitive; paged) Full section: `references/tool-catalogue.md`.

---
## `set_function_tag_comment`

Set a function tag's comment (Execute; G2) Full section: `references/tool-catalogue.md`.
