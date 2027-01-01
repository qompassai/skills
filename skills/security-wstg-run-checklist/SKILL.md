---
name: security-wstg-run-checklist
description: "Run an application-security testing pass over the project's own network-facing surfaces (phlow's MCP/A2A faces, rose's gRPC face, the MCP server collection), scoped from a pinned OWASP WSTG ID index: project applicability map, project-authored RPC/tool-call procedure deltas for APIT + ATHZ, and versioned WSTG citations as finding labels (incl. the buccaneer/HackerOne reporting taxonomy). Use when scoping or running a WSTG-anchored pass, labelling an application-security finding, or checking whether a WSTG category applies to a project surface. Upstream WSTG prose is CC BY-SA 4.0 and is never vendored here -- IDs, titles, and citations only; procedure text is project-authored or linked."
compatibility: Requires python3 (standard library only) for scripts/build_index.py and scripts/prose_scan.py, the pinned OWASP WSTG catalogues re-obtained from the upstream repository at the recorded pins for gate (a), and live access to the project faces under test; a pass is scoped only to the surfaces actually reachable in the session.
metadata:
  domain: research-and-evaluation
  content_label: offensive-security, privileged-ops
---

# WSTG Checklist -- application-security testing for project faces

## Purpose

The project has intake gates (model gate, gguf-radar), enforcement
(phlowgard `decide()`, the agent guardrails), and host/network
scanning (the OpenVAS seat). What it did not have is an
application-security *testing* practice for its own network-facing
surfaces. This skill is that practice, in checklist form: a pinned
index of OWASP Web Security Testing Guide (WSTG) test IDs, an
project applicability map that says which tests apply to which
project face and why the rest do not, and project-authored procedure
deltas that translate the API/authorization tests into the
tool-call vocabulary of MCP and gRPC faces.

## What this is NOT

- **Not a copy of the WSTG.** Upstream is CC BY-SA 4.0. This skill
  carries test IDs, titles, and citations only -- facts about the
  catalogue. No upstream procedure text is reproduced, paraphrased
  into, or adapted into any file here; where an upstream procedure
  is the procedure, the skill links it (versioned link) and the
  tester reads it at the source.
- **Not an MCP or a scanner.** A skill, by the project's skill-first
  doctrine: the checklist is knowledge plus two mechanical scripts,
  not a server. Automated probing belongs to the tools a pass
  already has (the OpenVAS seat for host/TLS posture, MCP contract
  testing for declared-vs-live schema).
- **Not a substitute for the layers it tests.** A WSTG pass produces
  findings about phlowgard, the SemFW passport layer, and the tool
  implementations. It does not replace their unit batteries, and a
  pass finding never silently edits them -- findings are filed,
  fixes are separate acts.
- **Not an offensive tool for other people's systems.** Passes run
  against project-owned faces, in seats or designated test
  workspaces. The one external workflow it touches is reporting:
  findings about *third-party* programs go out through the
  buccaneer/HackerOne workflow under that program's rules, labelled
  with this skill's taxonomy (below), never tested beyond what the
  program's scope allows.

## Honesty rules

- **Versioned citations only.** A WSTG reference is meaningless
  without its version: bare IDs are not stable across versions
  (measured at the pin: most v4.2 IDs were retitled, and many
  renumbered, in the v5.0 draft -- e.g. the GraphQL test is
  WSTG-v42-APIT-01 and WSTG-v50d-APIT-99). Every citation in a
  finding, a pass record, or a report names its version per the
  convention below.
- **N/A requires a reason.** A test leaves a pass as PASS, FAIL, or
  N/A-with-reason, where the reason is checkable against the named
  surface (the applicability map's rulings are written to be
  re-checked, and each carries its expiry condition).
- **A gate without its control is UNVERIFIED.** The index check and
  the prose scan (below) ship with positive controls; a clean run
  whose control did not trip in the same session is not evidence.
- **Titles are facts, prose is upstream's.** If a needed procedure
  exists only as upstream prose, link it. If some future component
  genuinely cannot be built without reproducing upstream prose,
  stop that component and record it -- do not vendor; a segregated
  CC BY-SA artefact is a different commission with its own ruling.

## The pin and the citation convention

The index  is the **v5.0 draft** catalogue: upstream
`master`'s generated `checklists/checklist.json` at commit
`cf79315acb1887a868da07d1db8d56d62e0b4d41` (136 tests, 13
categories). It is pinned over the last stable release (v4.2, 97
tests) for one reason: the project's named gaps live only in the
draft -- the API Testing expansion (APIT-02 BOLA, APIT-04 BFLA,
APIT-10 gRPC) does not exist in v4.2, whose entire API category is
a single GraphQL test. A v4.2-only index would omit the tests this
skill was commissioned for.

Citations:

- A draft test is cited `WSTG-v50d-<CAT>-<NN>` (project-local
  version tag: v5.0 draft at the pinned commit).
- A test with a v4.2 identity is also cited `WSTG-v42-<CAT>-<NN>`.
  The cross-reference is mechanical (normalised-title match,
  exact and one-to-one, computed by `scripts/build_index.py`):
  83 of 136 draft tests have one. Where the matcher finds none,
  the index records none -- near-miss retitles are noted in the
  pass record, never asserted in the index.
- **Finding label rule:** a finding is labelled with the test's
  **v4.2 citation where one exists, else its v50d citation** (the
  `finding_label` column of the index). Rationale: v4.2 is the
  stable, externally recognised taxonomy (the mapping review's
  candidate for the buccaneer/HackerOne reporting workflow), so
  findings stay comparable with the outside world wherever the
  stable taxonomy reaches; draft-only tests -- the project's core
  API gaps among them -- carry the draft citation until a stable
  release gives them one.

The full index is `references/index.md` (human) and
`references/index.json` (machine), both generated from the pinned
upstream files by `scripts/build_index.py`; never hand-edit them.

## The two surfaces (dual usability)

- **Through code:** `scripts/build_index.py check` re-derives the
  index from the pinned upstream catalogues and fails on any
  drift; `scripts/prose_scan.py` mechanically scans this skill's
  authored prose for upstream contamination. A pass is scoped by
  (category x surface) straight from the index and the map.
- **By hand:** `references/index.md` is the browsable checklist;
  `references/applicability-map.md` reads as a per-category
  ruling sheet; `references/rpc-deltas.md` reads as procedures a
  human tester can execute with an MCP client and a gRPC client.

## Workflow

1. **Scope the pass.** Choose categories from the index and
   surfaces from the applicability map (S1 phlow faces, S2 rose
   gRPC, S3 MCP collection, S4 hackerone-mcp as collection member). Record
   the scope as (category x surface) pairs before touching a face.
2. **Re-validate the instruments first** (controls, below): index
   check clean, prose scan clean with its planted-quote self-test
   tripped. A pass run on a drifted index is void.
3. **Run the deltas.** For APIT and ATHZ, execute the
   project-authored procedures in `references/rpc-deltas.md`. For
   other categories, follow the upstream procedure at its
   versioned reference link (in the index) as translated by the
   applicability map's ruling for that category.
4. **Record every in-scope test** as PASS, FAIL, or N/A-with-reason.
   FAILs are findings: label per the finding-label rule, name the
   surface, the exact calls made, and the observed vs expected
   refusal.
5. **File findings to their owners.** A finding against a SemFW
   property is also filed against the relevant hand-off (H1--H6)
   record -- the deltas name which hand-off each family indicts.
   Findings about third-party programs go to the buccaneer/
   HackerOne reporting workflow under its rules, labelled with the
   same taxonomy.
6. **Amend the map when reality moves.** If a ruling's expiry
   condition occurred (a face gained accounts, federation, GraphQL,
   WebSockets, a browser client, or Wasm), the map is amended in
   the same act that records the pass.

## Re-validating controls (verifier gates)

- **Gate (a) -- index integrity.** `scripts/build_index.py check`
  rebuilds the index from the two pinned upstream `checklist.json`
  files and deep-compares against the committed index. Any ID
  present in the skill but not upstream, missing, retitled, or
  re-cross-referenced fails the gate. Re-obtain the pinned files:
  clone `https://github.com/OWASP/wstg`, check out the master pin
  for `checklists/checklist.json`, and tag `v4.2` for
  `checklist/checklist.json`; the script's `--master-json` /
  `--v42-json` flags take their paths.
- **Gate (b) -- prose contamination.** `scripts/prose_scan.py`
  shingles upstream's `document/` prose at the pinned commit into
  word 8-grams and scans this skill's authored prose (SKILL.md,
  the map, the deltas) after stripping titles, citations, and URLs.
  Threshold: **zero** shared 8-grams tolerated. `--self-test`
  plants a verbatim upstream sentence into a scratch copy and must
  be caught; a scan whose self-test does not trip is UNVERIFIED.
  The generated index files are excluded by construction: they are
  built by script from IDs/titles/URLs only, and the builder never
  reads the upstream `objectives` field.
- **Gate (c) -- applicability spot-check.** Pick one N/A ruling
  from the map (the WASM category is the standing example) and
  re-derive it from the surface inventory it cites: census search,
  tree search, artefact search. If the searches contradict the
  ruling, the map is amended before any pass relies on it.

## Placement ()

This skill is mechanism, SFW-side: it tests the project's own faces
and labels findings for a public reporting workflow. It carries no
NSFW content and names no NSFW surface; the faces it scopes
(phlow, rose, the collection) are the shared/SFW infrastructure. It
lives in `skills/` with the project's other
mechanism skills.

## Provenance

Commissioned by the user 2026-12-06 (decision walk 7), earned by
the red-team/template mapping review
(`records/`),
which scoped it as ADAPT-SHAPE-ONLY: the IDs and structure are the
value; the prose stays upstream's. Upstream: OWASP/wstg, CC BY-SA
4.0 (licence verified from the repository's LICENSE file at the
pin); pins and gate results in the task record
(`records/`). Cross-references:
the SemFW record (`records/`) for the
passport-layer properties the APIT/ATHZ/SESS/BUSL deltas test --
its conflicts C1 (inspector advisory only) and C2
(`scope_source=user_granted` refused) are load-bearing in the
APIT-05/APIT-07 deltas; the MCP contract-testing skill for the
declared-vs-live schema checks the APIT-01 delta extends.

## Guardrails

- Preconditions: the pass scope is recorded as (category x surface) pairs before any face is touched, and both re-validating controls pass first — index check clean, prose scan clean with its planted-quote self-test tripped.
- Forbidden: vendoring or paraphrasing upstream WSTG procedure prose (IDs, titles, and citations only; CC BY-SA 4.0 stays upstream's); hand-editing the generated index files; asserting a cross-reference the mechanical matcher did not compute.
- Stop conditions: either control gate fails or drifts — the pass is void on a drifted index and stops until the instruments re-validate.
- user-escalation: findings against third-party programs leave only through the buccaneer/HackerOne reporting workflow under its rules; widening a pass to a surface outside the recorded scope is a fresh scoping act.

## Outputs

- Artefacts: the pass record — every in-scope (category x surface) test recorded PASS, FAIL, or N/A-with-reason — and the findings, each labelled per the finding-label rule (v4.2 citation where one exists, else the v50d citation) with surface, exact calls, and observed vs expected refusal.
- Homes: findings are filed to their owners (the SemFW hand-off records the deltas name; third-party findings to the buccaneer/HackerOne workflow); the index and map live in this skill's references/.
- Formats: references/index.json is the machine contract for the index; index.md is its human form — both generated by scripts/build_index.py, never hand-edited.
- Verification: gates (a) index integrity and (b) prose contamination pass in the same session as the pass that relies on them, and gate (c) spot-checks one N/A ruling against its cited inventory.
- Failure output: the void pass named as void with the failed gate — never results reported from a drifted index or an untripped prose scan.
