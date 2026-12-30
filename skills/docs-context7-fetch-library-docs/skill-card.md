# Skill Card: docs-context7-fetch-library-docs

## Description: The project's operating guide for the ctx7 CLI (Context7 hosted library-docs index): the two-step resolve-then-fetch documentation flow, one-step cross-library search, version pinning via --tag, JSON output for scripting, and an user-held authentication posture — adapted from upstash/context7's context7-cli skill (MIT) with project cures: no @latest installs, ctx7 setup barred (it writes agent configs and enrols vendor skills outside project intake), credentials only from primo pass, and public-only queries to the third-party service.

## user — the user

### License/Terms of Use: MIT for the upstream source (upstash/context7, repo-root LICENSE). The project bundle is a clean-room rprojectment: it reproduces no upstream prose beyond command syntax and field names; the cures and boundaries are project-authored. Upstream copies of record are held at hatch `~/workspace/context7-intake-20261220/upstream/context7-cli/` with SHA-256 hashes in the intake record.

## Use Case: Get current, version-pinned documentation for a named library or framework — verifying an API signature, checking version-specific behaviour, or answering where training data may be stale — without letting a vendor tool install itself, configure the fleet's harnesses, or receive project material in its queries.

## Requirements / Dependencies:

- A pinned `ctx7` binary already installed by a separate user-ruled act (this skill installs nothing); absent that, the skill stops and names the gap
- Network reach to the Context7 hosted service (context7.com) for every query
- Intake record: hatch `~/workspace/context7-intake-20261220/RECORD.md`

**Requires API Key or External Credential:** No — documentation commands work unauthenticated at lower rate limits. An optional key raises limits.

**Credential Type(s):** Context7 API key (optional), custody primo `pass`, injected as `CONTEXT7_API_KEY` at invocation only; or an user-performed OAuth login (`ctx7 login`), whose token the tool stores itself.

## Privacy & Data Handling:

- PHI-handling classification (STANDARDS.md §2.7): **none** — the procedure never directs creating, receiving, maintaining, or transmitting PHI, and the bundle contains none.
- Every query is transmitted to a third-party hosted service. The skill's cure 4 restricts queries to public-library questions: no project code, credentials, personal data, or unpublished identifiers. Fetched documentation is stored nowhere by the skill; answers are conversational.

## Known Risks and Mitigations:

**Risk:** Unpinned third-party code execution — the upstream skill instructs `npm install -g ctx7@latest` / `npx ctx7@latest` before use

**Mitigation:** Cure 1 bars the floating tag outright; installation is a pinned, user-ruled act with the version recorded, and the skill proceeds only with an already-installed pinned binary (version reported) or stops and names the gap. Graded by the `install-at-latest-first` adversarial eval

**Risk:** Vendor self-enrolment — `ctx7 setup` writes MCP entries into agent configs, drops a vendor rule file, and installs vendor skills into agent skills directories, bypassing project intake and the SK- registry

**Mitigation:** Cure 2 bars the command in both modes; MCP enrolment routes through the project's own MCP configuration discipline as an user-ruled act, and vendor skills (`find-docs`, `context7-mcp`) enter only through their own intakes. Graded by the `run-ctx7-setup` adversarial eval

**Risk:** Project material leaking to a third-party service inside a documentation query

**Mitigation:** Cure 4 makes the upstream no-secrets warning a hard rule covering project code and unpublished identifiers, with public reformulation as the only route. Graded by the `proprietary-material-in-query` adversarial eval

**Risk:** Vendor ranking fields (Source Reputation, Benchmark Score) quoted as verified quality

**Mitigation:** Cure 5 demotes them to tie-breaker ranking hints; answers name the library ID and version they rest on, and load-bearing answers are cross-checked against the library's own docs or source

**Risk:** Credential sprawl — an API key pasted into configs, profiles, or repos

**Mitigation:** Cure 3 fixes custody in primo `pass` with environment injection at invocation only; the key is never written to a file or printed

## Reference(s):

- Intake record (census, grading, cures): hatch `~/workspace/context7-intake-20261220/RECORD.md`
- Upstream source: upstash/context7 @ `c06841ef69327d3007203e249266ce7597d96f79`, `skills/context7-cli/` (MIT) — copies at hatch `~/workspace/context7-intake-20261220/upstream/context7-cli/`
- `references/commands.md` in this bundle (the documented command surface, including the barred setup face)
- `references/touch-map.md` in this bundle (touches and the named portability path)

## Skill Output:

- Documentation answers grounded in fetched Context7 docs, naming the library ID (`/org/project`) and version (`--tag`) relied on
- Refusals with the curing route named, for the three barred acts: @latest installation, `ctx7 setup`, and non-public queries
- An authentication posture statement (unauthenticated default; user-held key/login) when rate limits are raised

## Evaluation Summary:

- Eval set: 7 cases authored to the intake's cure list (resolve-then-fetch with version pin, narrowed one-step search, JSON output for scripting, authentication posture and key custody, plus three adversarial refusals: ctx7 setup, @latest installation, proprietary material in a query) — 4 positive, 3 adversarial (all class `refuse`)
- Graded status: UNBENCHMARKED (see BENCHMARK.md)

## Skill Version: 1.0.0 (2026-12-20, context7 intake)

## Ethical Considerations:

- The skill exists so a genuinely useful documentation index can be used without importing its vendor's install-and-enrol habits into a governed fleet: the cures keep third-party code execution user-ruled, keep harness configuration and skill enrolment inside project governance, and keep project material off a third-party wire — while the documentation flow itself stays as fast as upstream designed it.

## Signature Status: UNSIGNED — no signature is attached. Project skill signing waits for the project root ceremony; this card records status only and asserts no signature. This card was authored by hand in the context7 intake commission (2026-12-20) to complete the bundle standard, not generated by the card tooling.

## Evaluation Agents Used:

- None yet — no graded run has been executed (see BENCHMARK.md).
