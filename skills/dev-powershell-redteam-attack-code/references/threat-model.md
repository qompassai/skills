# Threat model table — PowerShell red team

Per-target threat model worksheet for
`dev-powershell-redteam-attack-code`. Fill one row set per target
module before attacks run; every category ends with a disposition —
attack executed (name it) or out of scope (name why).

| Category | Entry points to enumerate | Attacker position | What a break looks like |
|---|---|---|---|
| Command injection | parameters reaching Invoke-Expression, string-built command lines, pwsh -Command strings, [scriptblock]::Create on data | caller controlling parameter values | a probe value executes a command or changes which command runs |
| Argument injection | native command wrappers, splatted argument lists built from input | caller controlling parameter values | a value starting with `-` is consumed as a switch by the native tool |
| Credential exposure | source, .psd1 data, parameter defaults, verbose/transcript/history sinks, process command lines | anyone who can read logs, history, or process lists | a real or canary secret appears at a sink it should never reach |
| Policy misconceptions | docs/comments/design claims citing execution policy or constrained language mode | a user the design claims to constrain | the "control" is bypassed by a documented, ordinary mechanism |
| Remoting abuse | Invoke-Command targets from input, registered endpoints, JEA role capabilities, session configs | lower-privilege user with endpoint access | the session reaches files, native commands, or hosts beyond the granted cmdlets |
| Path handling | paths from data without -LiteralPath, computed delete/move roots, caller-supplied output paths | caller or hostile data source | a write/delete lands outside the intended tree, or a wildcard/reparse path is followed |
| Deserialization | Import-Clixml, ConvertFrom-Json, remoting payloads from uncontrolled files/responses | hostile file or API response | attacker-controlled objects or script content are materialised and used |
| Module loading | PSModulePath order, relative dot-sourcing, RequiredModules resolution | user who can write to an earlier path entry | a module other than the intended one loads |

Assets, in priority order: credentials and tokens; the integrity of
state-changing cmdlets (what they can be made to do); data the module
can read or write; the host's execution integrity.

Trust boundaries: caller → exported function; module → native
command; module → API/file system; remoting client → endpoint
session; data file/response → deserializer.
