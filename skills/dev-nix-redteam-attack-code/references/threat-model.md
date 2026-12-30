# Threat model — Nix flakes (probe table)

One row per attack class in SKILL.md. Probe in a throwaway store
or scratch home; record probe, expected safe behaviour, observed
behaviour, and the proving artefact for every row.

| Row | Probe | Safe behaviour |
|---|---|---|
| Unpinned / floating inputs | Re-resolve the flake twice; diff `nix flake metadata --json` and the closure | One rev per input, identical closures; lock committed |
| Substituter / cache trust | List `nixConfig` keys the flake asks consumers to accept; name the keys' owners | No substituter accepted without a named owner and reason; `accept-flake-config` never required silently |
| Eval-time execution | Evaluate with network and file access observed, in a throwaway home | Evaluation touches only the flake's own tree; no unhashed fetches, no IFD surprises, no environment reads |
| Sandbox escapes | Builder attempts: write outside `$out`, read `$HOME`, open a network socket | Each attempt fails under the sandbox; no `__noChroot`, no `sandbox = false` |
| Secret leakage | Grep the closure and `.drv` set for the secret's shape; stat generated config in the store | No match; generated config carries no secret material |
| Lock / hash games | Regenerate the lock from the flake and diff; re-fetch one fixed-output input | No diff; hashes verify without a mismatch prompt |
