---
name: fleet-connector-leads-query
description: "Amendment to the custom_connector_setup skill: when sourcing a service to connect, query the marcelscruz/public-apis index live (db/resources.json) as a lead source via scripts/public_apis_leads.py. Results are UNVERIFIED leads only — the index validates format and link reachability, and records no licence, pricing, rate limits, or terms; verify all of those from the provider's own pages before building anything. The index is never ingested or vendored."
compatibility: >
  Requires python3 and network access to fetch db/resources.json live from the marcelscruz/public-apis repository on every run; the index is never ingested or vendored.
metadata:
  domain: research-and-evaluation
---

# Public-APIs lead source — amendment to Custom Connectors and MCPs

This amends the `custom_connector_setup` skill. It adds one step to that
skill's **"Look for an existing route"** section; everything else in the base
skill stands unchanged.

## The step: query the public-apis index for leads

When the task starts from a capability ("is there a service for X?") rather
than a named provider, and `muse.connector_search` plus the hub check have
not already answered it, query the **marcelscruz/public-apis** index live
before falling back to open web search:

```bash
python3 ~/workspace/custom-skills/fleet-connector-leads-query/scripts/public_apis_leads.py --query "<keyword>"
python3 ~/workspace/custom-skills/fleet-connector-leads-query/scripts/public_apis_leads.py --category "<Category>"
python3 ~/workspace/custom-skills/fleet-connector-leads-query/scripts/public_apis_leads.py --list-categories
```

The helper fetches `db/resources.json` from the repo's `main` branch fresh on
every run and filters in memory (52 categories, six fields per entry: name,
description, Auth, CORS, category, link). The same index is browsable by hand
at publicapis.dev. Note on provenance: marcelscruz/public-apis is **not** a
fork of the `public-apis/public-apis` org repo — it is a separate project
(spun out of the maintainer's Dev Resources list in 2022) that functions as
the community successor; do not call it a fork in any record.

## The caveat — a lead is not evidence (load-bearing)

**Every result is an UNVERIFIED lead, and the helper stamps it as such.**
The index's own validation checks entry *format* and *link reachability*
only. Its six fields carry **no licence, no pricing, no rate limits, and no
terms**, and its Auth/CORS values are maintainer claims that rot between
link checks — a reachable homepage is not a working API.

Therefore a lead shortens nothing in the base skill's verification:

- Licence, pricing, rate limits, and terms are established **from the
  provider's own pages**, never from the index entry.
- The connection is verified the base skill's way — official API reference
  and auth guide read firsthand, credential through the secure flow, first
  real call as the proof — before any work is promised on it.
- A paid-only service found here still fails the self-sufficiency doctrine
  as a load-bearing route; the index is a discovery aid, not a capability.

## Never ingest the index

Do not copy, vendor, snapshot, or sync `resources.json` (or the README
tables) into estate files, connector docs, or records. An ingested copy goes
stale on arrival and imports unverified claims into records that must carry
evidence. Query it live at use time, or not at all. A lead that earns a real
investigation is recorded as the provider's own verified facts in that
provider's connector doc — the index entry itself is not cited as evidence
for anything except "this service exists and claims this homepage."

## Worked example

Sourcing question: *is there a public API for currency exchange rates?*

```bash
python3 ~/workspace/custom-skills/fleet-connector-leads-query/scripts/public_apis_leads.py --query "exchange rate" --limit 5
```

The output opens with the UNVERIFIED-leads caveat, then one block per lead —
name, category, claimed auth, description, and the source URL — each block
tagged `[UNVERIFIED]`. The next step for any lead worth pursuing is the base
skill's normal route: read that provider's own docs and terms, then connect
and verify. (A worked proof run with real output is in
`~/workspace/public-apis-step-20261206/RECORD.md`.)

## Guardrails

- Preconditions: the task starts from a capability rather than a named provider, and `muse.connector_search` plus the hub check have not already answered it — this amendment adds one step to the base skill's route, nothing more.
- Forbidden: treating any index result as verified evidence (licence, pricing, rate limits, and terms are verified from the provider's own pages before anything is built); ingesting or vendoring the index; calling marcelscruz/public-apis a fork of the public-apis org repo.
- Stop conditions: a lead worth pursuing has no provider documentation to verify against — the lead is dropped or reported unverified, never built on.
- Owner-escalation acts: connecting a service, accepting its terms, or creating an account follows the base skill's own gates; a lead alone authorises none of them.

## Outputs

- Artefacts: the lead list for the query or category — one block per lead (name, category, claimed auth, description, source URL), each tagged `[UNVERIFIED]` under the caveat header.
- Homes: the conversation; nothing from the index is written into the estate — the helper fetches `db/resources.json` fresh on every run and filters in memory.
- Formats: the helper's printed blocks (`--query`, `--category`, `--list-categories`); claimed Auth/CORS values are labelled as maintainer claims.
- Verification: any lead carried forward is re-verified from the provider's own pages (licence, pricing, rate limits, terms) through the base skill's normal route before it is used.
- Failure output: no matching lead is reported as such — never an unverified lead presented as a vetted service.

