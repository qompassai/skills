---
name: ai-mcp-mcp-skill-over-mcp-async-operate-vongola
description: >-
  Operate vongola-mcp, the read-only operator instrumentation
  for the vongola TLS gateway: cert_status, log_counters,
  routes_list, tls_stats, upstream_health. Use when checking
  gateway certificate state, route/upstream health, or TLS
  statistics, and when reasoning about the gateway itself
  (Pingora clean-room proxy, TLS 1.3 + ML-KEM hybrid, never a
  Tor exit). Trigger keywords: vongola, vongola-mcp,
  cert_status, upstream_health, tls_stats, gateway daemon,
  daemon.unavailable.
compatibility: Requires vongola-mcp installed on primo (/opt/vongola/bin/vongola-mcp) fronting the vongola gateway daemon the task names.
metadata:
  evidence:
    strength: self-reported
    supporting-families: 0
    maturity: unrated
  origin_lane: qompass
  content_label: sfw
---


# Vongola — gateway operator instrumentation

Sources of record (all read live 2026-12-19; census in
`references/live-census-20261219.md`): primo
`/opt/vongola/specs/{agent-card.json,server.json}` and the
mirror primo `~/.GH/Qompass/vongola`. The MCP server is
`vongola-mcp`, read-only operator instrumentation for the
vongola gateway (Qompass AI's clean-room Pingora-based
reverse proxy). **Vongola serves qompass.ai** — the
production daemon runs on the Oracle box; Caddy has been
stopped since October, and any Caddy-era claim about the
edge is stale by definition.

## Install and surface (5 tools, all read class)

Install of record: primo `/opt/vongola/bin/vongola-mcp`
(registry identity `ai.qompass/vongola`, rmcp, stdio, no
args; protocol era 2026-07-28). Do NOT probe the binary
with `--version` or other flags — this class of binary
ignores unknown args and serves stdio; version authority
is the specs pair and the tree.

`cert_status`, `log_counters`, `routes_list`, `tls_stats`,
`upstream_health` — the complete tool table
(`crates/vongola-mcp/src/tools.rs`: "There are no mutating
tools, and none can be added without changing this
table."). The server's only data path is HTTP GETs against
a running daemon's admin listener (`/api/state`,
`/metrics`): `vongola-mcp [--config PATH]`, default config
`./vongola.yaml`, the endpoint resolved from that config
on every call, the admin address required to be loopback,
the operator token read from the env var the config names.
The server also serves one MCP Apps resource,
`ui://vongola/edge-status`, rendered at read time from
live daemon data; it exposes no A2A endpoint.


## Deeper in this skill (generated index)

- full text: ~/workspace/custom-skills/ai-mcp-mcp-skill-over-mcp-async-operate-vongola/SKILL.md (~2286 est. tokens)
