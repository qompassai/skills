---
name: dev-python-redteam-attack-code
description: >-
  Red-team the owner's own Python code: adversarial testing of Python
  apps and services against the Python-ecosystem threat model —
  pickle and unsafe deserialization, SQL, command and template
  injection, SSRF, path traversal, dependency confusion, eval/exec
  surfaces — with a bounded attack harness and evidence discipline.
  Composes the security-* engagement family for method and bounds.
  Use when attacking, adversarially reviewing, or building an attack
  harness for Python code the owner owns. Trigger keywords: red team
  Python, pickle, unsafe deserialization, SSRF, path traversal,
  dependency confusion, eval exec, adversarial testing, own-code
  attack.
license: MIT
compatibility: >
  Requires Python managed by uv and pytest for the bounded attack harness, run only against the owner's own code in a local or otherwise authorised test environment with throwaway data. Third-party systems, other people's accounts and production data are out of scope — those need a separately authorised engagement.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# Python red team — attack your own code

One job: attack the owner's own Python code before someone else
does — sheepdog work: test your own flock's fences, with evidence.
The scope is the owner's own apps, services, and libraries in
Python, running in a local or otherwise authorised test
environment. Anything outside that scope is not this skill: work
against third-party systems, other people's accounts, or production
data belongs to a separately authorised engagement under
`security-engagement-govern-run`, or it does not happen. This skill
composes the engagement family for method —
`security-redteam-hackerone-run` for reporting discipline,
`security-wstg-run-checklist` for web-surface coverage,
`security-source-first-audit-run` for reading the code before
attacking it — and adds the Python-ecosystem threat model and
harness.

## The threat model

The classes that bite Python code, in the order they are worked:
unsafe deserialization (`pickle`, unsafe `yaml.load`, `marshal`,
`shelve`); injection (SQL built by string composition, `shell=True`
command composition, server-side templates rendered from user
strings); SSRF in server-side fetches of user-supplied URLs; path
traversal in file handling and archive extraction; dependency
confusion and loose pinning in the uv/pip supply chain; `eval` /
`exec` / dynamic-import surfaces; secrets and debug surfaces left
on; and unbounded inputs at every edge. The full table — surface,
attack shape, defence direction — is in
[references/threat-model.md](references/threat-model.md).

## Procedure

1. **Census the attack surface from the source.** Read the code
   first (`security-source-first-audit-run`): entry points (routes,
   CLI arguments, message consumers), every deserializer call,
   every subprocess/eval/exec/dynamic-import call, every outbound
   HTTP fetch, every path composed from input, and the resolved
   dependency set (`uv tree`, the lockfile). The census is a list
   of named surfaces; an attack with no surface behind it is
   theatre.
2. **Stand up the target locally.** The app runs in a test
   environment with throwaway data and test credentials only — the
   harness never points at production, a shared staging system with
   real data, or anyone else's deployment. State the target and
   its data class before the first attack runs.
3. **Build the harness as a pytest suite.** Attacks live in a
   separate tree (`tests_attacks/`) as ordinary pytest tests:
   payloads are data (files or constants), each test names the
   class and the surface it attacks, and an attack "succeeds" only
   on an observed effect — code executed, a file read outside the
   root, an internal address reached, a query's structure changed —
   asserted by the test, never by eyeballing output. The harness
   is bounded: named timeouts, named payload counts, no unbounded
   fuzz loops; a fuzz leg, when used, runs under a stated example
   budget (Hypothesis or a bounded corpus) against the local target
   only.
4. **Work the classes in threat-model order.** For each class:
   check the census for the surface; if present, run the attack;
   if absent, record the absence as a checked negative — a class
   with no surface is a result, not a skip.
5. **Write evidence, not impressions.** Every finding records: the
   surface (file and call), the exact input, the observed effect,
   the smallest reproduction (the harness test name), a severity
   judgement with its reason, and the defence direction from the
   threat-model table. A finding without a reproduction is a
   suspicion and is labelled as one.
6. **Close the loop.** A confirmed finding's attack test becomes a
   regression test in the main suite once the fix lands
   (`dev-python-testing-write-tests` owns suite shape;
   `dev-python-tdd-drive-development` owns the fix cycle: the
   failing attack test is the RED). Re-run the harness after the
   fix; the finding closes only when its attack now fails for the
   right reason.

## Dynamic tool loading

Minimal default surface: `uv`, `pytest`, `grep`-class source search.
Loads on stated conditions only: an HTTP client harness
(`httpx`/`requests` against the local target) when the surface is a
running service; Hypothesis when a bounded fuzz leg is commissioned;
dependency-audit tooling when the supply-chain class is worked.

## Gate

- `uv run pytest -q tests_attacks/` — the harness runs clean
  against the local target, every test named by class and surface.
- The census and findings are written: every threat-model class
  has a disposition — finding (with reproduction), checked
  negative, or no-surface — and no class is silently absent.
- Severity and evidence check: each finding names file, input,
  observed effect, and reproduction test; suspicions are labelled
  as suspicions.
- No attack ran against anything but the stated local/authorised
  target; the record names the target and its data class.

## Pitfalls

- **Attacking whatever is reachable** — scope is the owner's own
  code in a test environment; reachability is not authorisation.
  Catch: the target and its data class are stated before the first
  attack.
- **Scanner output as findings** — a linter flag is a lead, not
  evidence. Catch: no finding without an observed effect and a
  reproduction.
- **Payloads in the main suite** — attack tests in `tests/` blur
  the suite's job and its split count. Catch: attacks live in
  `tests_attacks/` until a fix promotes one to a regression test.
- **Real secrets or data as fixtures** — the harness then leaks
  what it was built to protect. Catch: throwaway data and test
  credentials only, named as such.
- **Fixing mid-attack** — patching a surface while the census is
  still running invalidates the negatives around it. Catch:
  complete the pass, then fix through the TDD cycle, then re-run.

## Guardrails

- Preconditions: the target and its data class stated before the first attack runs: the owner's own Python code, a local or authorised test environment, throwaway data only
- Forbidden: attacking third-party systems, other people's accounts or production data; real secrets or real data as fixtures; counting scanner output as a finding without an observed effect; fixing a surface mid-pass while the census is still running
- Stop conditions: the target turns out not to be the owner's own code or not a test environment — the pass stops before any attack runs against it
- Owner-escalation acts: any engagement beyond the owner's own code — a separately authorised engagement under security-engagement-govern-run with the system owner's written authorisation, named to the Owner, never assumed

## Outputs

- Artefacts: the surface census and the findings record: every threat-model class carries a disposition — finding, checked negative, or no-surface
- Homes: the attack harness in the target's tests_attacks/ tree (payloads as data); the findings record in the engagement's own record home
- Formats: each attack a bounded pytest test named by class and surface, succeeding only on an asserted observed effect; each finding records surface (file and call), exact input, observed effect, reproduction test, severity with reason, and defence direction
- Verification: uv run pytest -q tests_attacks/ runs clean against the local target, and the census reconciles: no threat-model class silently absent
- Failure output: a suspicion without an observed effect is reported as a suspicion, labelled as such — never promoted to a finding
