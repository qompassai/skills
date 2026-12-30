# Threat model — Godot games, user's own builds

The surface table for `dev-gdscript-redteam-attack-games`. Each row:
the surface, what the attacker controls, the attack, and the control
that closes it. Project-authored from public Godot and game-security
practice; no third-party text carried over.

## Save and state

| Surface | Attacker controls | Attack | Closing control |
|---|---|---|---|
| `user://` save (ConfigFile / JSON / store_var) | every byte | edit currency, unlocks, stats; reload | load-time validation of version, shape, ranges; server-side or design-side authority for anything that matters competitively |
| Save version field | the version value | replay an old save; claim a future version | monotonic version checks; migrations that re-validate; reject unknown future versions |
| Save dictionary shape | keys and value types | missing/extra keys, wrong types, oversized strings/arrays | shape check before use; named bounds on sizes and counts |
| Checksum / signature on save | the file and the algorithm (it ships in the build) | recompute after editing | treat as corruption detection only; never report as anti-tamper |
| Autoload / exported state | process memory, debug console | set values directly where the design claims integrity | no integrity claim for client-side state; authority lives server-side or the design accepts local cheating |

## RPC and network

| Surface | Attacker controls | Attack | Closing control |
|---|---|---|---|
| `@rpc("any_peer")` functions | arguments, timing, call rate, claimed identity | call authority-only functions (grant item, set score, kick) | authority-side check of sender, game state, and arguments on every call |
| `get_remote_sender_id()` | which peer it connected as | be treated as authenticated because an id exists | id is an identifier, not a credential; bind privileges to the connection the authority accepted |
| Replicated state (`MultiplayerSynchronizer`, replicated properties) | its own peer's writes | spoof state the authority should own | authority owns the property; peers propose, authority disposes |
| Argument payloads | sizes, nesting, types | oversized or malformed arguments to crash or stall the authority | named bounds validated before use; bounded work per call |
| Call rate | its own send rate | flood RPCs past design bounds | rate bounds per peer; disconnect policy for sustained abuse |

## Resource and script injection

| Surface | Attacker controls | Attack | Closing control |
|---|---|---|---|
| `load()` / `ResourceLoader` on influenced paths | the path string | path escape out of `res://` / `user://`; load an unintended resource | allowlist of loadable paths; canonicalise and check the prefix |
| `.tres` / `.res` from mods, downloads, save slots | the resource file, including script references | resource whose attached script is attacker code | never load resources from untrusted locations as trusted content; validate script references |
| `ProjectSettings.load_resource_pack` (`.pck`) | the pack file | replace or add scripts and scenes wholesale | load packs only from trusted, verified sources; a mod system that loads code is a code-execution feature and is reported as one |
| `Expression` on external strings | the string | evaluate code-shaped input where data was expected | never evaluate external strings; parse data with a data parser |
| GDScript compiled from strings / `load()` of `.gd` from writable paths | file contents | code execution from a data channel | no script loading from writable or user-supplied paths |
| `OS.execute` / `OS.create_process` | any composed argument | argument injection into a shell or helper | argv arrays only, fixed program names, no shell composition |

## Supporting surfaces

- **Randomness:** `seed()` with a predictable value (time, score,
  peer id) where draws must be unpredictable — demonstrate prediction
  of the next outcomes; closing control is a non-seeded or
  cryptographically sourced generator for the draws that matter.
- **Debug/export divergence:** validation or checks present only in
  debug builds; `assert()` used as a security control (stripped on
  export). Findings are validated against the exported build.
- **Update and download paths:** content fetched at runtime and then
  loaded (see the loader rows) or trusted (configuration, prices,
  entitlements) without integrity checks.
