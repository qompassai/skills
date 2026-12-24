---
name: ai-mcp-mcp-skill-over-mcp-async-search-fathom-ghidra
description: >-
  Search and scan a Ghidra program: byte patterns, instruction and inventory
  search, string census, IOC extraction, crypto / malware-behavior /
  anti-analysis detectors (blind spots stated), raw-byte disassembly, provider
  scripts, and user property maps. Covers 13 fathom tools (full section each):
  `detect_crypto_constants`, `detect_malware_behaviors`, `disassemble_bytes`,
  `extract_iocs_with_context`, `find_anti_analysis_techniques`,
  `get_property`, `list_properties`, `list_property_maps`, `list_scripts`,
  `list_strings`, `search_byte_patterns`, `search_instructions`,
  `search_inventory`. Use when bytes, instructions, names or strings must be
  found; IOCs, crypto constants, malware behaviors or anti-analysis techniques
  scanned for (blind spots stated); a byte range disassembled without a
  containing function; or provider scripts or user properties censused.
  Trigger keywords: fathom ghidra search, search_byte_patterns,
  search_instructions, list_strings, crypto constants, property maps.
---

# Fathom Ghidra search — patterns, strings, detectors, properties

> Folded family skill. Coverage is per tool — every tool below carries a
> one-line summary, and its full section (call shape, worked example,
> verification, near-miss neighbours, failure modes, proof) lives in
> `references/tool-catalogue.md`; the layer's coverage index maps each
> tool to this skill. Generated from the tools' live schemas (fathom 0.9.9,
> tools/list of 2026-12-19) plus reviewed operator enrichment. Where
> this file and the live server disagree, the live server wins —
> re-derive with `session_info` and a fresh tools/list.

Thirteen read tools in four groups: caller-specified search (search_byte_patterns over raw bytes, search_instructions over the analyzed listing, search_inventory across functions/symbols/strings, list_strings as the string census), roster detectors (detect_crypto_constants, detect_malware_behaviors, find_anti_analysis_techniques, extract_iocs_with_context), raw decode (disassemble_bytes), and the supporting censuses (list_scripts — fathom's provider scripts with digests; list_property_maps / list_properties / get_property — the per-address user-property store). The detectors' partial statuses and unknowns are part of their answers: an empty findings list is never an all-clear unless the coverage line and the unknowns say so. All proven on the proof-subject-binary fixture by the ghidra suite (RUN 2026-12-19, fathom 0.9.9).

## The workflow — how the family composes

1. **Pick the search substrate first.** Raw bytes (incl. data and undecoded regions) → `search_byte_patterns` (hex pairs / ?? wildcards; a malformed pattern refuses invalid_request and never runs reinterpreted). Decoded listing → `search_instructions`. Names across inventories → `search_inventory` (then verify the hit with the dedicated census). Strings → `list_strings` first: it reports BOTH defined strings and derived data strings, and it is the input set whose size denominators every string-based claim.
2. **Disassemble where no function covers.** `disassemble_bytes` decodes a caller-addressed range (length bounded 1..=4096 — oversize refuses, never truncates) and reports listing_agreement; agreement below the decoded count is a divergence finding, not a rounding.
3. **Detectors: findings + coverage + unknowns, always together.** `detect_crypto_constants` (empty is exact only when examined = total), `extract_iocs_with_context` (zero findings over zero strings is an empty census), `detect_malware_behaviors` (partial BY DESIGN — the static_code unknown means statically linked / dynamically resolved APIs are unmatched, so absence of findings is never a cleanliness verdict), `find_anti_analysis_techniques` (partial; the instruction_set unknown scopes the instruction leg to x86 mnemonics). Any report that drops the unknowns has misread the tool.
4. **Properties: maps before values.** `list_property_maps` → `list_properties` → `get_property` (address + map). An absent map answers partial with a property_map unknown — the absence contract; never transcribe it as a stored empty value. User properties, program options (projects skill), and bookmarks are three different stores.
5. **Scripts are discoverability, not execution.** `list_scripts` gives the provider roster with SHA-256 digests and the run_by_fathom flag: only FathomExportAnalysis.java is on fathom's own execution path; the il2cpp and mutation scripts are present, flagged false, and their presence proves nothing ran.

Read-before-author routing: everything here reads or scans. Acting on a finding — patching bytes, setting properties, creating bookmarks — is authoring-side sibling work, verified afterwards by re-running the same search.

## Tool catalogue — one line per tool

The full per-tool sections live in `references/tool-catalogue.md`, in the order below: call shape, worked example, output and verification, near-miss neighbours, failure modes, and proof for every tool. The one-line summaries below are the routing index; the catalogue sections are the contract.

Names the catalogue sections use that this index does not otherwise repeat — error codes, argument and field names, and near-miss neighbour tools: `get_function_pcode`, `get_program_options`, `list_analyzers`, `list_data_type_categories`, `list_projects`, `search_data_types`.

## `detect_crypto_constants`

Known cryptographic constant tables in initialized memory (algorithm inferred) Full section: `references/tool-catalogue.md`.

---
## `detect_malware_behaviors`

Capability indicators from imports and strings (inferred; not a verdict) Full section: `references/tool-catalogue.md`.

---
## `disassemble_bytes`

Read-only linear disassembly of up to 4,096 bytes from an address Full section: `references/tool-catalogue.md`.

---
## `extract_iocs_with_context`

URLs, IPs, domains, emails, registry keys, and paths in strings, with referencing functions Full section: `references/tool-catalogue.md`.

---
## `find_anti_analysis_techniques`

Anti-debug, anti-VM, and timing indicators from imports, instructions, strings Full section: `references/tool-catalogue.md`.

---
## `get_property`

Value of one user property map at one address Full section: `references/tool-catalogue.md`.

---
## `list_properties`

User property map entries, optionally one map (paged) Full section: `references/tool-catalogue.md`.

---
## `list_property_maps`

User property maps with value classes and sizes (paged) Full section: `references/tool-catalogue.md`.

---
## `list_scripts`

Scripts in fathom's provider script dir, with digests Full section: `references/tool-catalogue.md`.

---
## `list_strings`

Defined-string inventory with addresses; offset/limit page the retained rows Full section: `references/tool-catalogue.md`.

---
## `search_byte_patterns`

Masked byte-pattern search over initialized memory ('48 8b ?? 05'; paged) Full section: `references/tool-catalogue.md`.

---
## `search_instructions`

Instructions by exact mnemonic or rendered-text substring (paged) Full section: `references/tool-catalogue.md`.

---
## `search_inventory`

Substring search across functions, symbols, and strings Full section: `references/tool-catalogue.md`.
