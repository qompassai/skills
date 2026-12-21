# Trip state and gate-comparison rules — the documented basis

## State discipline (SKILL.md §"Keep the trip state")

- State is the minimum machine-readable state, stored in the trip owner
  record's private working files as the owner's job state only: booking
  and source fingerprints; traveller relationship and count; the
  as-booked itinerary; paid total and currency; fare terms; current
  facts; the last comparison and any pending fare candidate; last
  notified facts and fingerprints; failure counts; the identifiers of
  the jobs that exist; the monitoring rules version; and, under
  notices, the fingerprint and time of each notice sent.
- Never stored: full messages, raw provider output, names, ticket
  numbers, identity documents, contact or payment details, loyalty
  numbers, or trusted-traveller identifiers.
- A top-level trip object stays current on every write: first departure
  and last arrival as offset-bearing timestamps across every leg, and a
  cancelled flag that becomes true once a cancellation with no
  replacement is confirmed.

## Gate-comparison rule

- Each leg's last notified facts are kept in their own object — at
  least departure gate, terminal, departure estimate, and status —
  apart from the current facts any run may overwrite; the first gate
  ever seen for the leg is kept separately.
- Gate comparisons read the last notified gate, or the first observed
  gate while no notice has named one — never the previous run's
  reading.
- Only a sent notice that names a gate updates the last notified gate.
- A state file written before those objects existed gets its last
  notified facts rebuilt from the gates its recorded notices carried,
  and its first observed gate from the first gate the next run sees.

## Notice deduplication

Before each notice, its stable fingerprint is persisted in the state
file and one concise activity is added to the owner record. The same
fingerprint is never sent or logged twice. A failed read is not
evidence that nothing changed; after three consecutive expected
failures from one source, one activity records that source's coverage
as degraded.
