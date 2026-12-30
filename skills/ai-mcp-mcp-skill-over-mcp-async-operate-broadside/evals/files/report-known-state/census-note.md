# Live-state note (as read by the skill's lane, 2026-12-19)

- primo /opt/broadside/specs/server.json + agent-card.json: broadside 0.2.0, identity ai.qompass/broadside, 5 tools, 3 resources.
- Deploy gate: exactly one dist hash, passing verify receipt for the identical hash, confirm:true per call (flowguard_broadside_deploy), live read-back after rsync.
- Every build/verify/deploy/live_check appends to the append-only broadside.receipt v1 log.
- The README tracker (68%, 2026-11-10) is stale; do not cite it.
