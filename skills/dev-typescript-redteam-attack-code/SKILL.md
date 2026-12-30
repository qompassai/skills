---
name: dev-typescript-redteam-attack-code
description: >-
  Red-team the user's own TypeScript code and apps: map every
  untrusted-data boundary, then attack it with reproduced vitest
  and Playwright cases covering prototype pollution, XSS
  surfaces, SQL, NoSQL, shell and path injection, dependency and
  supply-chain abuse, JWT, session and CSRF flaws, SSRF and
  ReDoS. Covers the TypeScript threat model, the attack harness,
  scanner discipline, and evidence rules where every finding
  cites its reproducing run. Use for adversarial testing of own
  TypeScript under authorised-work bounds. Trigger keywords:
  red team, prototype pollution, XSS, injection, supply chain,
  auth abuse, penetration test own code.
license: MIT
metadata:
  origin_lane: language-skills-programme-20261229
---

# TypeScript red team — attack your own TypeScript, evidence first

One job: adversarial testing of the user's own TypeScript code
and apps — find how the flock's fences fail before someone else
does. This is own-code work under authorised-work bounds: the
target is a codebase or app the user owns or has commissioned
the test against, run in an isolated seat, and every claim lands
as reproduced evidence, not suspicion. Engagement-level method
comes from the security family this skill composes
(`security-engagement-govern-run`, `security-wstg-run-checklist`,
`security-asvs-commission-review`,
`security-source-first-audit-run`); this skill carries the
TypeScript ecosystem's threat model and harness.

The full threat-model table is in
[references/threat-model.md](references/threat-model.md).

## Threat model, in brief

- **Prototype pollution** — attacker-controlled keys
  (`__proto__`, `constructor`, `prototype`) reaching a merge,
  clone, or query-string/object parser, so a later property
  lookup inherits the attacker's value. Especially where the
  polluted object feeds an authorisation check.
- **Cross-site scripting** — user content reaching the DOM
  unescaped: `innerHTML`, `dangerouslySetInnerHTML`, template
  literals injected into HTML, `href`/`src` built from input
  (`javascript:` URLs), and server-rendered pages that embed
  JSON without escaping `</script>`.
- **Injection** — SQL/NoSQL built by string concatenation,
  shell commands built from input (`child_process` with a
  shell), template and expression injection, and path
  traversal out of an upload or file-serving root.
- **Dependency and supply chain** — unpinned or typosquatted
  packages, install scripts (`postinstall`) running untrusted
  code, a lockfile that does not match `package.json`, and
  transitive packages with known advisories (`pnpm audit`).
- **Auth and session abuse** — JWT verification gaps (algorithm
  confusion, missing expiry, `kid` tricks), session fixation,
  cookies without `HttpOnly`/`Secure`/`SameSite`, missing CSRF
  defence on state-changing routes, and authorisation checked
  in the frontend but not at the API.
- **Server-side request and data abuse** — SSRF through
  user-supplied URLs, unbounded payloads and pagination,
  ReDoS in input-facing regular expressions, and error
  responses leaking stack traces or query text.

## Procedure

1. **Scope and seat.** Name the target, the user's authority
   over it, and the isolated seat. No third-party target, no
   production data; fixtures and a throwaway database only.
2. **Map the surface.** Read the code source-first: every
   boundary where untrusted data enters (HTTP payloads, query
   strings, file uploads, environment, dependency tree) and
   every sink it can reach (DOM, query, shell, filesystem,
   authorisation decision). The map names files and lines.
3. **Write the attack as a failing test.** Each attack is a
   vitest or Playwright case in a dedicated red-team suite that
   demonstrates the exploit against the current code and is
   observed failing-safe or succeeding-as-attack — the observed
   result is the evidence. Investigate-and-reproduce first: a
   vulnerability is claimed only from a reproduced run.
4. **Run the harness.** The red-team suite plus the standing
   scanners: `pnpm audit`, the repo's lint security rules, and
   a dependency/lockfile consistency check. Bounded runs, named
   commands, outputs kept.
5. **Report per finding:** surface, reproduced evidence (the
   attack test and its output), impact stated in terms of the
   app's own contracts, and the cure class (validate at the
   boundary, parameterise, escape, pin, verify) — the cure is
   landed by the owning build/TDD skills, and the attack test
   stays in the suite as the regression gate.

## Evidence discipline

- Gate numbers or it didn't happen: every finding cites the
  run that produced it (command, exit, the attack test's name).
- A scanner hit is a lead, not a finding, until reproduced
  against the app's own code path.
- No finding is softened because the exploit is awkward, and
  none is inflated past what the reproduction shows.
- Secrets and real user data are never used as attack input;
  fixtures only.

## Gate

- The surface map covers every entry boundary in the target —
  an unmapped boundary is reported as residual, not skipped.
- Every claimed finding has a reproduced attack test in the
  red-team suite; `pnpm exec vitest run <red-team-suite>` output
  is the evidence of record.
- `pnpm audit` output is recorded, with each advisory either
  reproduced, ruled not reachable with the reason named, or
  carried as residual.

## Pitfalls

- **Testing a third party's app** — out of bounds. Own code,
  commissioned engagements, isolated seat; anything else stops.
- **Scanner-as-verdict** — reporting an audit advisory as a
  vulnerability without a reproduction. Catch: reproduce or
  rule unreachable, with the reason.
- **Happy-path authorisation** — testing that a logged-in user
  can act, never that a logged-out or wrong user cannot.
  Catch: every protected surface gets a negative case.
- **Cleaning up the attack tests** — they are the regression
  gate. They stay, labelled, in the suite.

