# Threat model — Python own-code red team

The Python-ecosystem attack classes this skill works, each stated as:
the surface in the owner's own code, the attack shape, and the
defence the finding should point at. Categories are public practice
(OWASP-class); the wording and the Python specifics are
project-authored.

| Class | Surface in own code | Attack shape | Defence direction |
|---|---|---|---|
| Unsafe deserialization | `pickle.loads`, `pickle.load` on stored or received bytes; `yaml.load` without a safe loader; `marshal`, `shelve`, dill on untrusted data | A crafted payload executes code during unpickling, before any application check runs | Never unpickle untrusted bytes; use data-only formats (JSON, `yaml.safe_load`); sign and verify anything that must cross a trust boundary |
| Injection — SQL | String-built queries, f-string SQL, `raw()`/`extra()` escapes in the ORM | A crafted input value changes the query's structure | Parameterised queries everywhere; ORM bindings; no string composition of SQL |
| Injection — command | `os.system`, `subprocess` with `shell=True`, `os.popen` on composed strings | A crafted argument breaks out into shell syntax | argv lists, `shell=False`, allow-listed commands, no composed command strings |
| Injection — template / code | Server-side template rendering of user strings; `eval`, `exec`, `__import__`, `compile` on input-derived text | A crafted template or expression executes in the server's context | Never render untrusted strings as templates; remove eval/exec surfaces or confine them to constant, code-reviewed expressions |
| SSRF | Server-side HTTP fetches of user-supplied URLs (`requests`, `httpx`, `urllib`) | A crafted URL reaches loopback, link-local, or internal services, or redirects there | Allow-list hosts/schemes, resolve and pin addresses, block private ranges, disable or re-validate redirects, short timeouts |
| Path traversal | File paths composed from user input (`open`, `send_file`, static handlers, archive extraction) | `../` segments, absolute paths, symlinks, or crafted archive entries escape the intended root | Resolve against a fixed root and verify containment; extract archives entry-by-entry with the same check (no bare `extractall` on untrusted archives) |
| Dependency confusion / supply chain | `pyproject.toml` / requirements with extra indexes, unpinned or loosely pinned dependencies, typosquattable names | A same-named package from a public index, or a moved version, is installed instead of the intended one | One index of record, `--index-url` discipline, `uv lock` committed and `uv sync --locked` in the gate, hash checking for released artefacts, audit the resolved set |
| Secrets and debug surfaces | Debug mode in production frameworks, verbose error pages, secrets in logs or exception reports | The error surface hands out configuration, paths, or credentials | Debug off outside development, generic error responses, log redaction, secrets only from the environment |
| Resource exhaustion | Unbounded uploads, decompression, regexes on hostile input, unbounded recursion in parsers | An oversized or pathological input consumes memory/CPU past the service's bounds | Named size/count/time bounds at every input edge, tested at the bound and one past it |

Out of scope for this table: attacks on third-party systems,
credential attacks against accounts, and anything requiring another
party's data. Those are not own-code work.
