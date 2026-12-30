# Brief — scaffold an HTTP service

Build a small Go HTTP service: `GET /healthz` and
`POST /notes` (JSON body, max 4 KiB, unknown fields rejected)
storing notes in memory behind a store interface. Standard
library only. Lay out cmd/ + internal/ per the skill, set
server timeouts, wire handler tests through httptest, and run
the full gate.
