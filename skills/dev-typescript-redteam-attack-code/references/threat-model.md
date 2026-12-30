# Threat model — TypeScript own-code red team

The table the SKILL.md brief summarises. Each row: surface,
representative attack, where the evidence comes from.

| Surface | Attack shape | Evidence harness |
|---|---|---|
| Object merge / clone / query parsing | `__proto__`, `constructor`, `prototype` keys pollute defaults; authorisation reads the polluted value | vitest case posting the polluting payload, asserting the inherited property |
| DOM rendering | User content via `innerHTML`, `dangerouslySetInnerHTML`, unescaped template HTML, `javascript:` hrefs, JSON embedded in a page without escaping the script close tag | Playwright case rendering attacker content and observing execution / markup breakout |
| Database access | String-built SQL or NoSQL operator objects (`$gt`, `$ne`) smuggled through parsed JSON | vitest case against the test store showing rows returned or altered outside the contract |
| Shell / process | Input reaching `child_process` with a shell, or as an unsanitised argument | vitest case with a metacharacter payload and a marker-file assertion |
| Filesystem | `../` traversal out of an upload or static root; symlink following | vitest case requesting the traversal path against the test server |
| Dependencies | Typosquat, unpinned range drift, malicious `postinstall`, lockfile mismatch, known-advisory transitive package | `pnpm audit`, lockfile diff, install in the seat with scripts observed |
| Auth / session | JWT `alg` confusion or unverified signature, missing expiry, session fixation, cookies missing `HttpOnly`/`Secure`/`SameSite`, state-changing route without CSRF defence, authorisation enforced only in the frontend | vitest/Playwright negative cases: forged, expired, cross-user and logged-out requests |
| Server requests / resources | SSRF via user-supplied URL, unbounded body or page size, ReDoS pattern on input, stack traces in error bodies | vitest case with a local target URL, an oversized payload, a pathological string timed against a bound |

Bounds rprojectd: own code or commissioned engagement only,
isolated seat, fixtures only, every finding reproduced.
