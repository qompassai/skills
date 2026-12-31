---
name: dev-nix-redteam-attack-code
description: >-
  Red-team the Owner's own Nix flakes and modules: unpinned or floating
  inputs, substituter and cache trust (extra-substituters, trusted keys,
  accept-flake-config), eval-time code execution, sandbox escapes in
  derivations, and secret leakage into the world-readable store, with
  census-first probing in a throwaway store and a reproduction for every
  finding. Use when adversarially reviewing an estate flake, auditing a
  flake before accepting its config or cache, or checking a derivation set
  for sandbox and secret-handling holes. Trigger keywords: nix red team,
  flake audit, substituter trust, eval injection, sandbox escape, store
  secret leak, supply chain.
license: MIT
compatibility: >
  Requires Nix with flakes on a machine where a throwaway store and home can be stood up for probing, and a target limited to the Owner's own flakes and modules (or a target named in an engagement record under the security-* family). The Owner's real store and accounts are never the probe target.
metadata:
  origin_lane: language-skills-programme-20261229
  content_label: sfw
---

# Nix red team — attacking the Owner's own flakes

One job: adversarially review the Owner's own Nix flakes and
modules — attack the fences of our own flock before someone else
does. Nix's attack surface is unusual: evaluation itself is code
execution, the store is world-readable, and a flake's inputs are a
supply chain. This skill carries that threat model and the harness
for exercising it; engagement method (scope, authorisation,
evidence handling) composes the `security-*` family
(`security-engagement-govern-run`,
`security-source-first-audit-run`) and is not restated here.

## Bounds

Authorised work only: the Owner's own flakes, modules, and
derivations, or a target named in an engagement record. Every
finding is reproduced against a copy or a throwaway store where
the attack is destructive; the original flake is evidence, never
the test bench. A finding without a reproduction is a suspicion —
label it as one.

## Threat model — where a flake can be attacked

- **Unpinned and floating inputs.** A branch name, a channel, a
  `<nixpkgs>` lookup, or a missing `flake.lock` means the code you
  reviewed is not the code that builds. Attack: evaluate the same
  flake twice against different resolutions and diff the closure.
- **Substituter and cache trust.** `nixConfig` in a flake
  (`extra-substituters`, `extra-trusted-public-keys`) asks every
  consumer to trust a binary cache; `accept-flake-config` turns
  that ask into a silent yes. A malicious or compromised
  substituter serves trojaned binaries that no source review can
  see. Attack: list what a flake asks consumers to trust, and what
  accepting it would let a cache serve.
- **Eval-time code execution.** Evaluation runs arbitrary code:
  `builtins.fetchurl` / `fetchTarball` without a hash, import-from-derivation,
  `builtins.readFile` / `readDir` on attacker-chosen paths, a
  `flake.nix` that reads the evaluating machine's environment or
  files. Anyone who can get a victim to run `nix flake check` on
  a hostile flake owns the evaluating account. Attack: evaluate
  in a throwaway user/store and observe what evaluation alone
  touches — network, files outside the flake, the environment.
- **Sandbox escapes in derivations.** `__noChroot`,
  `sandbox = false`, impure environment variables passed through,
  `requiredSystemFeatures` abuse, builders that fetch from the
  network outside fixed-output fetchers, build hooks and
  `postInstall` shell that interpolates unescaped data. Attack:
  a builder that tries to write outside `$out`, read `$HOME`, or
  reach the network — under a correct sandbox each must fail;
  each success is a finding with the mechanism named.
- **Secret leakage into the store.** Secrets interpolated into
  strings become store paths: world-readable, copied by
  `nix copy`, visible in `.drv` files and build logs. Attack:
  grep the built closure and the `.drv` set for the secret's
  shape; check generated config files' store permissions.
- **Lock and hash games.** A hand-edited `flake.lock`, a fetcher
  whose hash was accepted after a mismatch without asking why
  the content changed, `flake = false` inputs that skip locking.
  Attack: re-lock from the flake and diff; a difference is drift
  or tampering until explained.

The full table, with a probe per row, is in
[references/threat-model.md](references/threat-model.md).

## Harness and procedure

1. **Census first (read-only):** `nix flake metadata --json`,
   the lock, every input's rev and hash, every `nixConfig` key,
   every fetcher and its hash, every sandbox-relevant attribute
   (`grep -rn '__noChroot\|sandbox\|fetchurl\|fetchTarball\|readFile' .`).
2. **Probe in a throwaway home:** a scratch user or
   `NIX_STORE_DIR` / `--store` under a temp dir, network observed,
   so eval-time and build-time attacks land on the harness, not
   the estate.
3. **Run one attack per threat row**, cheapest first (eval-time
   probes before builds, builds before VM-class probes), and
   record for each: the probe, the expected safe behaviour, the
   observed behaviour, the artefact (command output, closure
   listing, drv path) that proves it.
4. **Grade findings by mechanism, not vibes:** what an attacker
   gains (evaluating account, built closure, every consumer of
   the cache), what precondition it needs, and the smallest cure
   (pin it, hash it, drop the substituter, move the secret out of
   the store, restore the sandbox).
5. **Re-run the census after cures** and confirm each finding's
   probe now meets its expected safe behaviour; a cure without a
   re-probe is a claim, not a result.

## Gate

- The census artefact exists and covers every input, fetcher,
  `nixConfig` key, and sandbox-relevant attribute in the target.
- Every threat-model row is dispositioned: probed-clean (probe
  and output named), finding (reproduction + cure), or not
  applicable (reason named). No silent rows.
- The target still passes its own gate afterwards
  (`nix flake check`, per `dev-nix-testing-write-tests`) — a
  review that breaks the flake and leaves it broken is not done.

## Pitfalls

- **Reviewing source while the lock builds something else** —
  census the lock and the closure, not just `flake.nix`.
- **Accepting a hash mismatch as routine** — content at a pinned
  address changed; that is the finding until explained.
- **Probing on the real store or the Owner's account** — eval-time
  attacks are real code execution; the throwaway home is the
  harness, not a courtesy.
- **Findings without reproductions** — suspicion labelled as
  suspicion, never upgraded in the summary.

## Guardrails

- Preconditions: a target inside scope (the Owner's own flake or module, or an engagement-named target), and a throwaway store/home for probing
- Forbidden: attacking a third party's flake, cache, or infrastructure without an engagement record; probing in the Owner's real store; accepting a flake's config or substituter as part of an audit; reporting a suspicion as a finding without a reproduction
- Stop conditions: a finding cannot be reproduced in the throwaway store, or the target's scope is unclear — stop and surface it rather than widening the probe
- Owner-escalation acts: standing up a named engagement for an out-of-scope target, and rotating a leaked secret's value — both are Owner acts the audit recommends, never performs silently

## Outputs

- Artefacts: the audit report: census, per-threat-row dispositions, and reproductions for every finding
- Homes: the engagement/audit record for the target; probe artefacts stay in the throwaway store and are named, not kept
- Formats: threat-model rows dispositioned one by one (probed-clean with output named, finding with reproduction and cure, or not-applicable with reason)
- Verification: every finding carries its reproduction against the closure or .drv set, and a cured finding is re-probed on a fresh build
- Failure output: the unreproduced suspicion reported as unproven, with what was probed — never upgraded to a finding on plausibility
