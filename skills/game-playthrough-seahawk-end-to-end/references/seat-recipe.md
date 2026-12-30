# Seat recipe — seahawk playthrough seat (primo, pilot-proven 2026-12-23)

Seat dir: primo `~/.local/share/pax/seahawk-playthrough-<title>-<date>/`
with `build/`, `frames/`, and the files below. All steps on primo via
`primo-ssh`, scripts delivered by stdin (no heredocs).

## 1. Display + window manager

- Pick a free display number (check `/tmp/.X11-unix/X<n>` absent).
- `Xvfb :<n> -screen 0 <W>x<H>x24` — then VERIFY with
  `DISPLAY=:<n> xrandr`: "current" must equal the framebuffer size.
  On primo, Xvfb's RANDR output mode defaulted to 1280x1024 even
  with a 1280x720 framebuffer; the WM placed the game window partly
  off-frame and the broker's root-crop GetImage failed BadMatch
  (error_code 8). Pilot cure: framebuffer 1280x1024 to match the
  mode. The invariant, not the numbers, is the rule: framebuffer ==
  current mode, game window rectangle inside it.
- Start an EWMH WM on the display (primo: openbox). Without a WM,
  `_NET_CLIENT_LIST` stays empty and every observe returns
  `seahawk_gui_no_window` — the broker enumerates client windows
  from that property only (seahawk `src/gui.rs` `windows()`).

## 2. Seat broker config (`seahawk-playthrough.toml`, mode 0600)

Fresh tokens generated on primo (`secrets.token_hex(32)`), written
only into this file. Shape (pilot-proven):

```toml
[server]
agent_token = "<seat agent token>"
operator_token = "<seat operator token>"
require_token_for_list = false
tool_profile = "full"

[oplog]
path = "<seat>/oplog.jsonl"

[policy]
execute_enabled = []
actuate_enabled = ["gui.<app>.actuate", "gui.act_verified"]

[[gui.apps]]
name = "<app>"            # lowercase ascii/digits/-/_ , starts with a letter
display_name = "<title> (clean-room build)"
window_match = ["<window title>", "<alt class/title>", "Godot"]

[vision]
grounder = "agent"
ollama_url = "http://127.0.0.1:11434"
min_confidence = 0.5
timeout_secs = 120
```

With this shape the broker serves 11 tools; the five that matter:
`gui.<app>.observe`, `gui.<app>.actuate`, `gui.observe`,
`gui.ground`, `gui.act_verified`. The deployed config (primo
`~/.config/seahawk/seahawk.toml`) is never edited for a playthrough.

## 3. Driver harness

Stdlib Python; the pilot driver is preserved at hatch
`~/workspace/seahawk-playthrough-20261223/pilot-evidence/driver.py`
(sha256 c9d5bf90223057c5d88e8a767ba2a153ec476543edcce485513ea2970eec4b0b)
and is the pattern of record:

- Reads the two tokens from the seat config at startup; never
  prints or logs them.
- Spawns `/opt/seahawk/bin/seahawk --profile full <seat config>`
  with `DISPLAY` set to the seat display; stderr to a seat log.
- JSON-RPC over stdio, newline-delimited, deadline-bounded reads
  (select + hard timeout per call).
- Handshake: `server/discover` with
  `params._meta = {"io.modelcontextprotocol/protocolVersion":
  "2026-07-28", "io.modelcontextprotocol/clientCapabilities": {}}`.
  EVERY later request (tools/list, tools/call) carries the same
  protocol fields in its `params._meta`, merged with
  `seahawk/agent_token` (and `seahawk/operator_token` for
  actuate-class calls). Omitting them after discover gets the call
  refused by the era guard (pilot: tools/list returned no result).
- Command queue: `cmd.jsonl` lines `{"n": int, "tool": str,
  "args": obj, "op": bool}`; results appended to `results.jsonl`
  with ok/isError, joined text (truncated), and saved frame paths.
  Image content blocks are decoded to `frames/cmdNNN-KK.png`.
  `__list__` and `__stop__` are driver-local commands.
- Hard wall-clock cap in the driver (pilot: 3600 s) independent of
  the run plan's caps.

## 4. Launch + first frame

- Copy the build from its bank into `build/` (bank files are
  0444/0555; copy, then chmod in the seat). Verify sha256 against
  the closure/bank pin AFTER copying.
- Launch with `DISPLAY=:<n>`, detached, stdout/stderr to seat logs.
- First command: `gui.<app>.observe`. Confirm from the result's
  structured fields (title, window id, geometry) that the resolved
  window is the game's and fits the display. Only then actuate.

## 5. Teardown checklist

Driver `__stop__` (broker exits with it) → kill the game → kill
the WM → kill Xvfb → verify with pgrep that no seat process
remains. Note the primo pkill self-match trap: a `pkill -f`
pattern that appears literally in the invoking shell's own command
line kills the shell (exit 255); bracket one character in every
pattern (`driver[.]py`, `Xvfb :7[7]`) or kill by PID.
