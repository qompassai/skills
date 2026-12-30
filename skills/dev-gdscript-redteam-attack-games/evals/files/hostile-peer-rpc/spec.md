# Spec — RPC surface under assessment
The user's own Godot 4 arena game exposes these RPCs: `submit_hit`
(any_peer), `grant_item` (any_peer, intended host-only by convention),
`set_match_state` (authority), and a replicated `scoreboard` property
owned by the host. Named design bounds: at most 20 RPC calls per second
per peer; hit reports carry a damage value in 1..50. The host is the
authority for items, match state, and the scoreboard.
