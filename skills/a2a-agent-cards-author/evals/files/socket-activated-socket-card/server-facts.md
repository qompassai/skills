# Server facts (from the server's own repo)

- Server: an NTRanch MCP server that clients never spawn. A systemd user
  unit `relay.socket` listens on the unix socket `~/run/relay.sock`
  (filesystem permissions 0600, owner-only) and starts
  `~/.local/bin/relay` per connection; the per-connection wire
  protocol is MCP over stdio to that socket. There is no network listener.
- server.json: name `art.ntranch.relay`, title "Relay", version "1.1.0".
- Studio: NTRanch.
