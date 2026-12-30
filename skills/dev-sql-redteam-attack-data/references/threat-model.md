# Threat-model probe table — dev-sql-redteam-attack-data

Per-surface probes for the user's own databases. Each row: the
surface, the deciding probe shape, and what proves the fence held
or failed. Probes run as the named role, on the named target,
under the SKILL.md authorised bounds and stop conditions.

| Surface | Probe shape | Fence held | Fence failed |
|---|---|---|---|
| Concatenated query in app code | Canary-directed boolean/time payload through the app parameter | Parameter bound; canary unreachable, response invariant | Response varies with payload; canary row reachable |
| Dynamic identifier / ORDER BY | Allowlist-escape value (valid column plus expression) | Rejected or treated as a literal identifier error | Expression evaluated; ordering or error leaks structure |
| Second-order injection | Store a payload value, trigger the later code path that reuses it | Stored value stays data in every later use | Later statement executes the stored payload |
| PL/pgSQL dynamic SQL | Call the function with a crafted argument | Argument bound or validated; no statement change | Function executes attacker-shaped SQL |
| Role escalation via PUBLIC | As the low role, exercise the PUBLIC-granted object | Object is intentionally public and read-safe | Write, execute, or sensitive read succeeds |
| Membership / SET ROLE | As the low role, attempt SET ROLE and inherited-privilege actions | Permission denied on every attempt | Any action succeeds under the stronger role |
| RLS — missing command policy | As tenant A, UPDATE/DELETE rows of tenant B by primary key | Zero rows affected | Rows affected; policy gap proven by count |
| RLS — view leak | As tenant A, select through the reporting view | Only tenant A rows returned | Tenant B rows returned (view runs as owner) |
| SECURITY DEFINER search_path | Create a shadow object in a writable schema earlier in the path, call the function | Function pins search_path; shadow never runs | Shadow object executes with definer rights |
| File / program surface | As the app role, attempt COPY TO PROGRAM and file-read functions | Permission denied (superuser-only) | Any success — critical finding, stop and report |

Provenance: project-authored for the language-skills programme,
2026-12-29, from public OWASP-class threat categories rprojectd in
project words; no third-party text carried over.
