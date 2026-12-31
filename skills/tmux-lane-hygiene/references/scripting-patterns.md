# Scripting patterns

Primary source: the tmux manual page (`man tmux`) on the host — target
grammar (`session:window.pane`, `session:window`, `%<pane-id>`,
`@<window-id>`), the FORMATS section, control mode (`-C`), and the
`send-keys` / `capture-pane` / `wait-for` command contracts. Patterns
below are stated in project terms; command semantics are the manual's.

## Targets and formats

- Prefer stable IDs in scripts: capture `#{pane_id}` (`%n`) and
  `#{window_id}` (`@n`) once, from a formats query, and address by ID —
  indices renumber when windows close.
- Inspection query of record:
  `tmux list-panes -a -F '#{session_name}:#{window_index}.#{pane_index} #{pane_id} cmd=#{pane_current_command} pid=#{pane_pid} dead=#{pane_dead} path=#{pane_current_path}'`
- `pane_dead` plus `remain-on-exit` is how a finished command's pane
  stays readable; a dead pane with no `remain-on-exit` is gone, and its
  output with it — another reason lane output also goes to a file.

## Sending input

- Literal text: `tmux send-keys -t <target> -l -- '<text>'`, then
  `tmux send-keys -t <target> Enter` as a separate call. `-l` disables
  key-name lookup; `--` ends option parsing so text starting with `-`
  is not eaten as flags.
- Named keys (`C-c`, `Escape`, `Down`, `Enter`) go without `-l`.
- Paste buffers (`load-buffer` / `paste-buffer -p` for bracketed paste)
  are the route for multi-line content a program must receive as a
  paste rather than as typed lines — but project lane cues still go by
  handoff file + one-line pointer (see SKILL.md), because a human may
  need to re-send them.

## Waiting and completion

- Sentinel pattern: run `<cmd>; echo "__DONE_<nonce>:$?"` and poll
  `capture-pane -p -S -<n>` for the marker. The nonce keeps a stale
  marker in scrollback from reading as this run's completion.
- `wait-for` channels (`wait-for -S <chan>` / `wait-for <chan>`) are a
  real synchronisation primitive but race if the signal fires before
  the waiter blocks; the sentinel poll is the default, `wait-for` is
  for in-tmux coordination (hooks, run-shell) where both sides are
  tmux's own.
- Hooks (`set-hook -g pane-died`, `session-closed`) suit watchers that
  must react without polling; a watcher's finding is still verified by
  capture before it is reported.

## Control mode

- `tmux -C attach-session -t <target>` speaks the control protocol:
  commands are entered as text, replies are framed by
  `%begin <time> <num> <flags>` … `%end` (or `%error`), and pane output
  arrives as `%output %<pane-id> <escaped data>` notifications
  alongside `%layout-change`, `%session-changed`, and friends.
- Use it when a program drives tmux (dashboards, lane monitors); use
  plain commands when a human drives. Never mix a control-mode client
  and blind `send-keys` timing assumptions in the same workflow.
- Control mode is a client connection, not a back door: it carries the
  same authority as the attaching user, so it attaches only to servers
  and sessions the user owns.

## Sockets

- Default server socket lives under `$TMUX_TMPDIR` (default `/tmp`),
  named by `-L` label or `-S` path. Project lanes run on the default
  server. Experimental agent-owned servers use a private `-L` label so
  their teardown cannot touch lane or user sessions, and their socket
  directory is mode 700 — a tmux socket is full control of its server
  for anyone who can connect to it, so socket paths are never placed in
  shared or world-readable directories.
