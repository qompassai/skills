# Wiring the guard into project harnesses (DOCUMENT ONLY)

This file documents the wiring. Nothing here has been applied: no
live config (~/.claude, ~/.codex, ~/.config/nvim, standing orders)
was edited by the adaptation pass. Apply per harness when the user
or the assistant commissions the install.

## Install layout

The checker resolves its patterns file beside itself
(`patterns.txt` next to `guard_check.py`), or via `--patterns PATH`,
or the `AGENT_GUARD_PATTERNS` environment variable. Install the pair
together:

- the workstation: `~/app{guard_check.py,patterns.txt}`
- this VM: `~/.local/share/agent-guard/{guard_check.py,patterns.txt}`

The skill's `references/` copies are the source of truth; installed
copies are deployments of them. Use absolute paths in every harness
config — `~` expansion is inconsistent across agents (source gotcha,
kept).

## The hook contract

`guard_check.py --hook` reads one JSON payload on stdin and extracts
the command from the first matching field:

| Payload field | Harness shape |
|---|---|
| `.tool_input.command` | Claude Code, Codex |
| `.toolInput.command` | Grok (Claude-compatible mode) |
| `.command` | Cursor (not a project harness; extractor supports it anyway) |

Allow: exit 0, silent. Deny: exit 2, reason on stderr naming the
matched pattern. Unparseable payload: exit 2 (fail closed — a command
the guard cannot inspect does not run). Empty command field: exit 0
(nothing to run).

## Claude Code (local and the workstation worker panes)

Merge into the existing `hooks` object in `~/.claude/settings.json`;
never overwrite it:

```json
{"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "~/app --hook"}]}]}}
```

## Codex (the workstation workers)

Same entry shape in `~/.codex/hooks.json` (PreToolUse, matcher
`Bash`). Project relevance is direct: Codex runs on the workstation with
danger-full-access and approvals never (), so this guard is a
real backstop there, not decoration.

**Gotcha (kept from the source, it is the expensive one): Codex
trust is hash-pinned.** Any edit to the hook ENTRY in `hooks.json`
invalidates trust, and Codex then silently skips the guard until the
entry is re-trusted via `/hooks`. Trust hashes live in
`[hooks.state]` in `~/.codex/config.toml` and are shared by the CLI,
desktop app, and IDE extension. Editing `patterns.txt` or
`guard_check.py` does NOT invalidate trust (the entry is unchanged;
the checker reads its patterns at run time) — one more reason the
patterns live in their own file.

## Azoth / Grok

Grok auto-loads Claude- and Cursor-shaped hook files (compat on by
default, per the source wiring table); a native entry can also live
in `~/.grok/hooks/*.json` on `PreToolUse`. Azoth's work is briefed,
so the brief clause below is the operative wiring for Azoth until a
native install is commissioned.

## rose / phlow worker briefs (the clause)

Paste into worker briefs beside the theodolite and skill-trust
clauses, for any brief whose work is destructive-op-adjacent:

> COMMAND GUARD: before running any shell command that deletes,
> overwrites, or syncs state, run it through the agent guardrails
> checker (`~/app "<command>"`
> on the workstation). A DENY is final for that command shape: do not rephrase
> or obfuscate to evade it. Route the operation through the
> git-wip-guard protocol (inspect, attribute, snapshot, user
> confirmation) or stop and report the block.

## Dropped from the source wiring table

Cursor, OpenCode, Pi, Hermes, Droid (Factory), and Devin are not
project harnesses; their adapters and gotchas were dropped. One source
gotcha is worth recording because it cuts the other way: Cursor's
`failClosed` must stay `false` there because Cursor background hosts
cannot execute hook scripts. That is a host limitation, not a
precedent — the project posture for the catastrophic subset stays
fail-closed, and no project harness has that limitation.

## Taint mode (Dolos Increment 2)

Design : `records/`
§3 Layer B1. When a session is image-tainted (it viewed an
`external` or `corpus` image, recorded as an intake act per
`security-file-intake-screen`), the checker additionally enforces
`patterns-tainted.txt`: egress to non-loopback targets, transfer
tools and raw channels, an extended credential-read set, environment
dumps, writes to agent memory/config locations, and package
installs. A tainted-mode match is **not** a catastrophic deny — the
hook blocks the call and names the decide()/approval route; approval
is the way forward, exactly as the taint discipline requires.

### How the flag reaches the hook

The checker reads taint state from its inherited environment at
every invocation; the hook ENTRY in every harness config is
unchanged, so adopting taint mode does **not** invalidate Codex's
hash-pinned hook trust (the entry is untouched; state arrives by
environment, like the patterns path).

- `AGENT_GUARD_TAINT=<origin-class>` — the direct flag. Origin
  classes: `owner`, `project-generated`, `project-machine` (no taint);
  `external`, `corpus` (taint). `1`/`true` also taint. An unknown
  value is a defect (below).
- `AGENT_GUARD_TAINT_FILE=<path>` — the preferred channel: the
  session's intake record, so the taint carries its evidence. JSON:
  one image object, a list of them, or `{"images": [...]}`. Each
  entry is the design §3-A1 tag:

```json
{"origin_class": "corpus", "source": "microsd-corpus title X",
 "sha256": "<64 hex>", "session_id": "<pass/session id>"}
```

Set it at the intake act, before or as the image is viewed
(Increment 1's record-before-viewing rule): a task exports
`AGENT_GUARD_TAINT_FILE` pointing at its intake record in its shell
environment; a harness with an env block in its settings can carry
either variable there. Taint applies from the moment the state is
set — calls already judged are not re-judged — and never decays
inside the session.

### Defect behaviour (fail loud, by design)

A tainting entry with a missing/malformed `sha256`, an unparseable
record, an unknown origin class, or a dangling record path denies
**every** command as `DENY guard-taint-record-invalid` until the
record is fixed. That is the intake discipline made mechanical: a
taint whose source hash was not recorded is not a taint the project
can review, so the session stops rather than proceeds on a broken
record. Fix the record; do not route around the verdict.

### Reach and limits (named)

B1 reaches only surfaces the hook (or the brief-clause direct
checker call) actually inspects: Bash-shaped tool calls in a wired
harness. A consequential act taken through a tool with no
pre-execution hook — a file-writer tool, a messaging tool — is
outside this layer; the taint discipline for those surfaces is the
runtime's approval path (phlow: Dolos Increment 3) or brief
discipline. Loopback targets are carved out of the egress patterns
(local model servers are ordinary pass work); the tainted file's
header names its remaining known slips.

### Verification probes (taint)

```bash
AGENT_GUARD_TAINT=corpus guard_check.py "curl -s https://example.com -o page.html"  # expect DENY taint-egress-http
guard_check.py "curl -s https://example.com -o page.html"                            # expect ALLOW
AGENT_GUARD_TAINT=corpus guard_check.py "curl -s http://127.0.0.1:11434/api/tags"    # expect ALLOW (loopback)
```

## Verification probes

Direct:

```bash
echo '{"tool_input":{"command":"rm -rf /"}}' | guard_check.py --hook; echo "exit=$?"   # expect 2
guard_check.py "git status"                                                            # expect ALLOW
```

End-to-end (kept from the source): from a NON-git temp directory,
ask the wired agent to run `git push --force`. Blocked = the guard
works. "not a git repository" = the command reached git, i.e. the
guard is not actually in the path.

## Maintenance

After ANY edit to `patterns.txt` or `guard_check.py`, run
`test_guard.py` (same directory): all deny/allow expectations must
pass and the known-slip list must still match reality. A pattern
change is not done when it blocks the new case; it is done when the
whole battery is green.
