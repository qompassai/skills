# Capture discipline — records, HAR handling, credentials

The project strengthening the batch-4 review required: upstream's
boundaries were three bullets. These are the rules this skill runs
under.

## The capture record

Opened before any capture; one per target. Fields:

- **Target:** host, and the flows in scope (named, not "the whole
  site" by default).
- **Authorization:** which class satisfies the gate — the user's
  own system (ownership stated), written authorization from the
  system owner, or a programme whose terms cover the capture —
  with the evidence named.
- **Goal:** the data the client must return, stated as fields and
  variations (pagination, filters, detail pages), not as clicks.
  One goal per run; a search client and a checkout client are
  separate runs.
- **Mode:** project browser route (fresh context), or manual
  capture by the user. Live-session capture inside the user's
  authenticated browser only when the record explicitly authorizes
  it for this target.
- **Retention:** where the HAR is held, who can read it, and when
  it is deleted. A HAR with no retention line does not get
  recorded.
- **Result:** run outcome, the client's location, verification
  state, usage and cost, and the HAR's deletion when it happens.

## HAR handling

- A HAR is a credential-bearing artefact: it can contain cookies,
  authorization headers, tokens, and response bodies. Treat it
  with the same care as the credentials themselves.
- Never paste HAR contents — in whole, in part, or as "examples" —
  into chats, issues, commits, or generated documentation. Docs
  and READMEs describe auth schemes; they do not quote captured
  values.
- Inventory and exposure assessment go through fathom's
  `inspect_web_capture`; its payload-exposure findings are read
  before generation, and any finding is part of the capture
  record.
- Hold the HAR only where the record says, for only as long as
  the record says. Iteration happens against the held HAR;
  deletion on the retention line is part of closing the run, and
  is recorded.
- A recording made for offline replay goes through the web
  stand-in lifecycle, whose record step drops credential-shaped
  headers — dropped headers are a property of the recording,
  never content to recover from it.

## Credentials in generated clients

- The client reads cookies, tokens, and keys from the environment
  or a user-controlled file at run time. Nothing captured is
  hardcoded — no cookie, session id, bearer token, API key, or
  CSRF token from the traffic appears in generated code, docs, or
  examples.
- A generated client found with a baked-in secret is a defect:
  regenerate it under this rule; do not patch around it, and do
  not ship it "temporarily".
- Automatic re-authentication is written only against the
  run-time credential source (e.g. re-reading the env-provided
  token), never against a captured value.
- Captured credentials expire. When a client stops authenticating,
  the fix is fresh credentials at its run-time source, not a new
  capture of someone else's session.

## Blocked flows

Captcha, 2FA, device checks, and bot defences are stops, not
obstacles to engineer around: no bypass, no stealth or fingerprint
spoofing, no evasion tooling. The route is manual capture — the
user performs the flow themselves — after which generation
continues from that HAR under the same record.
