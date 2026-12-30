# Skills conformance mapping — the dedicated scenarios

Acceptance detail behind §5 of the body. Source: the
primary-source review of `modelcontextprotocol/conformance` and
`modelcontextprotocol/ext-skills` recorded in the Apps skill's
`references/primary-sources.md` §§2 and 3.

## Status of the scenarios

The conformance repo carries **dedicated server and client
skills scenarios**. Under SEP-1730, protocol extensions are
`not_scored` in the frozen requirement sets (extensions are not
required for any tier), so — as with Apps and Tasks — the
project proof substitutes and the substitution is named per
scenario. The suite's harness speaks HTTP to a URL endpoint;
project servers are stdio and era-guarded, so an official suite
run is a separate harness act, never folded silently into a
serving gate, and never claimed when it did not happen.

## The scenario groups, one by one

1. **Enumeration** — `skills/list` returns the served set,
   complete and well-formed. Project proof: the fixture-set
   listing assertion.
2. **Manifest** — manifest entries carry each skill's
   frontmatter verbatim and the entry shape matches the schema.
   Project proof: byte-equality of served frontmatter against
   the fixture's on-disk `SKILL.md` frontmatter.
3. **Directory** — `resources/directory/read` walks a served
   skill's tree (where `directoryRead` is declared). Project
   proof: the walk of a multi-file fixture skill, listing its
   references before any fetch. Where a build does not declare
   the capability, the disposition is N/A-with-reason, recorded,
   never silently skipped.
4. **Capabilities** — the advertised extension shape matches
   what the server actually implements (no declared-but-absent
   `directoryRead`). Project proof: capability assertions in the
   scripted session, cross-checked against the methods exercised.
5. **Verification** — per-file SHA-256 digests in `sha256:{hex}`
   form recompute against the served bytes. Project proof: full
   recomputation over the fixture set, with the count recorded
   (files checked, mismatches found), plus the tamper case in
   the adversarial half showing detection fires.
6. **No-prefetch** — a client can enumerate and decide without
   fetching skill bodies; the manifest alone is sufficient for
   the decision. Project proof: the scripted client performs a
   list-only session and asserts no `skills/get` was needed —
   or issued — to reach its decision.
7. **Negative cases** — unknown `skill://` URIs, malformed
   requests, and digest mismatches are typed refusals or
   detectable failures, never hangs, partial silent successes,
   or panics. Project proof: the adversarial half of the protocol
   proof.

## Client-side scenarios

The repo also carries client skills scenarios (a consuming
host's behaviour: approval, fetch discipline, identity
handling). No project host consumes served skills yet; those
scenarios bind the first project consumer lane, which names
them in its record. Recorded here so the mapping is complete
and the consumer lane does not rediscover them. The approval
scenarios are the conformance face of the host-consent
contract specified in §4 of the body (default-deny runtime
declaration; approval bound to the identity pair and the
`skills/get` digests; restrictions at either level win) —
specified now, enforced when that first consumer implements
it.
