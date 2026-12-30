# Recording routes — per surface

The rule: record the session **on the surface where the outcome
shows up**, with the smallest real route that captures the actual
session. A fabricated, re-enacted, or re-typed recording is a
firing offence. If a route renders a recording (e.g. a terminal
byte stream rendered to frames), the raw recording is preserved in
the bundle and the render is named as a render of it — never passed
off as a camera capture.

## Project routes of record

| Surface | Route | Raw record kept |
|---|---|---|
| Terminal / CLI / TUI (hatch) | Interactive shell in a tmux pane (120×32) under `script(1)` (`script -q -O <typescript> -T <timing>`), driven live by the performing agent via `tmux send-keys`; rendered to MP4 by the project renderer (`pyte` replay of the recorded byte stream at recorded timing, idle gaps capped at 3.0 s — cap declared in the bundle) | `session.typescript` + `session.timing` |
| MCP server (stdio) | Drive the real server from the recorded terminal: spawn the binary, speak JSON-RPC over stdio with the era handshake the server's skill prescribes; the whole exchange is in the terminal record | as above + the JSON-RPC transcript files the drive produced |
| MCP server (remote / primo install of record) | The recorded terminal on hatch drives the install of record via `~/workspace/bin/primo-ssh`; the commands and their real output are the session | as above |
| Conversational / refusal-contract skills | The session **is** a terminal working session: the performer does the real checks the skill prescribes in the terminal (reads the governing documents, probes the real state), then issues its answer in the terminal (written as its work product and displayed). Substitution named in the bundle: the surface is the agent's working session, recorded in its real medium | as above |
| Web / browser surfaces | Playwright `recordVideo` (or CDP screencast) of the real driven session — Tan's own route; on this project, primo-side where a browser exists. Not available on hatch (no browser) — name the gap, do not fake it | the Playwright video + trace |
| Editor surfaces (Neovim etc.) | Isolated instance on the target machine (never the user's live editor — standing user rule), driven headlessly or in tmux; terminal route above for the TUI form | as above |
| GUI / desktop | Xvfb + `ffmpeg x11grab` of the real application on the machine that has it (primo) | the x11grab MP4 (already a video; no render step) |

## Video spec (all rendered/recorded deliverables)

H.264, yuv420p, silent AAC track, `+faststart`, 1280×720 for
terminal renders — the project phone-playable spec. Poster = the
frame at the moment the run's end state is fully visible (default:
final frame). Key screenshots = frames at named moments in the
session (first evidence, the decisive action, the end state).

## Renderer of record (hatch)

`~/workspace/pstack-verification-20261221/tools/render_session.py`
(seat venv: pyte + Pillow). It replays the recorded byte stream
through a terminal emulator at the recorded timing — every frame
is the terminal state the recording produced at that moment. It
re-performs nothing and invents nothing; a byte that was not in
the recording cannot appear in the video.
