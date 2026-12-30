# Threat model — C# red team (own code)

Per-surface attack table for the owner's C# project. Each row: the
surface, the attack, the defended behaviour the harness asserts.
Severity is always from demonstrated effect (see SKILL.md).

| Surface | Attack | Defended behaviour asserted |
|---|---|---|
| BinaryFormatter / NetDataContractSerializer / SoapFormatter / LosFormatter anywhere | gadget-chain payload over untrusted bytes | serializer absent from the codebase; input rejected before any deserialization |
| JSON with TypeNameHandling enabled | $type confusion to an unintended type | type handling off (None); unknown shapes rejected as data errors |
| EF Core raw SQL / ADO.NET built by interpolation | quote and UNION payloads in every string parameter | parameterised commands only; payload treated as a literal value |
| Process launch built from strings | shell metacharacters in arguments | ProcessStartInfo.ArgumentList; argument passed as one literal argv entry |
| JWT validation | alg confusion (none / RS256→HS256), missing issuer/audience/lifetime | full TokenValidationParameters; forged tokens rejected with 401 |
| Cookies and session | missing flags, no rotation on privilege change | HttpOnly + Secure + SameSite set; session id rotates at login and privilege change |
| Authorisation per route | IDOR / route enumeration: write route missing the read route's check | every route carries its check; cross-account access returns 403/404 |
| Password reset | token guessing, reuse, long lifetime | CSPRNG token, single use, short named lifetime |
| User-supplied URL fetch (SSRF) | redirect chain to link-local / metadata addresses | allowlist or resolved-address containment; redirects re-validated |
| File download/upload paths | ../ traversal, both separator styles, absolute paths | canonicalised path contained under the named root; escapes rejected |
| Upload and decompression | oversized payload, decompression bomb | named size bounds enforced during read, not after |
| Regex over untrusted input | catastrophic-backtracking payload | every regex carries a timeout; timeout surfaces as a rejection |
| Error responses | stack traces, connection strings, internal paths | generic client error; detail in server logs only |
| Unity save/profile data | tampered save deserialized and trusted | save data validated as untrusted input; integrity check before use |
| Unity network messages | forged RPC values trusted server-side | server validates every client claim; client values are hints, never state |
| Unity local storage | tokens in PlayerPrefs / plaintext files | no secrets in client storage; tokens short-lived and scoped |
