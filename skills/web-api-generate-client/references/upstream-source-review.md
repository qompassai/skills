# Upstream source review — `rae` CLI (`src/reverse_api/`)

The build precondition the batch-4 review named: the `rae` CLI
source had never been read. This record discharges it.

- **Tree:** hatch
  `~/workspace/skill-batch4-20261219/.fetch-pax/rae-full/`, pin
  `562e11efdb6d468d4d105b661ffe4ef4332bae2b`, package version
  0.17.0 (`pyproject.toml`).
- **Coverage:** all 60 files under `src/reverse_api/` read in
  full — ~16,100 lines of Python (`cli.py` 2,742; `base_engineer.py`
  854; `auto_engineer.py` 761; `engineer.py` 598; the six other
  engineer backends; `browser.py`; `chrome_mcp.py`;
  `agent_browser.py`; `config.py`; `session.py`; `utils.py`; the
  REPL/TUI files), the 20 prompt templates under `prompts/`, and
  `cursor_bridge/run.mjs` + `package.json`. Static read as
  untrusted data; **nothing was executed, imported, or installed.**

## What the CLI actually is

A multi-SDK agent application, not a thin driver. A browser
performs a task (or a human does, in manual mode) while traffic is
recorded as a HAR; a model session is then pointed at the HAR file
on disk and writes a typed client in one of ten output languages,
with the run's state (history, message logs, SDK session ids for
resume) held under `~/.reverse-api/`. Browser providers:
`chrome-mcp` (the user's own Chrome via Chrome DevTools MCP),
`auto` (Playwright MCP, fresh browser, HAR recorded), and
`agent-browser` (Vercel's CLI, driven from the model's shell).
Model backends (`sdk` config, default `claude` /
`claude-sonnet-4-6`, `config.py`): claude, opencode, copilot,
cursor, codex, hermes.

## Claim-by-claim: the review vs the source

1. **"A browser performs the task while the CLI reads the site's
   real network traffic (HAR); a model writes a typed, runnable
   client." — CONFIRMED**, with one correction: manual mode
   (`browser.py`, `ManualBrowser`) is human-browsed, not
   agent-driven, and its class docstring claims it uses "your
   actual Chrome browser with existing profile" while the code
   launches Chrome with a fresh temporary profile
   (`browser.py:305,314-316`) and deletes it after — logins do not
   carry over on that path. The carry-over path is `chrome-mcp`
   only.
2. **Providers as described — CONFIRMED.** `chrome-mcp` attaches
   via `--autoConnect` to the user's running Chrome and keeps no
   HAR (`chrome_mcp.py:140-152`; `auto_engineer.py:153-154` sets
   the HAR path for every provider *except* chrome-mcp; its MCP
   config carries no HAR argument). `auto` wires the HAR path into
   the Playwright MCP in all backends. Default provider for new
   configs is `chrome-mcp` (`config.py`). Package pins are mixed:
   the Playwright MCP is exactly pinned
   (`rae-playwright-mcp@0.0.9`, with a comment explaining that
   `@latest` would reach users unreviewed) and
   `chrome-devtools-mcp@1.12` is launched with
   `--no-usage-statistics`; other packages float (below).
3. **Skill-prose care (dry-run preflight, exit codes, error kinds,
   cost reporting) — CONFIRMED at the CLI surface.** `cli.py`
   implements `agent --dry-run` with the checks the skill describes
   (prompt, URL, provider, SDK key presence, node/npx, Chrome
   connection, output-dir writability), exit codes 0/1/2, the
   seven-value `error_kind` taxonomy, and a JSON result whose
   `usage.total_cost_usd` is normalized from the backends'
   `estimated_cost_usd` (the raw backends never use the
   `total_cost_usd` key; Copilot reports $0 as
   subscription-bundled, Cursor leaves a 0.0 placeholder,
   `pricing.calculate_cost` silently falls back to Sonnet 4.6
   prices for unknown models — guarded by its in-tree callers,
   which check `get_model_pricing` first).
4. **"The generated client must read credentials from the
   environment or a user-controlled file, never hardcoded out of
   the capture." — CONTRADICTED, in the CLI's own words.** That
   sentence is the upstream *skill prose* (`sessions.md`). The
   CLI's generation prompts mandate the opposite as a stated core
   principle: "Hardcode all credentials, cookies, tokens, and
   session data you discover. No env vars, no config files, no
   manual setup required" (`prompts/auto/system.md:8`;
   `prompts/engineer/system.md:3,12`), repeated in the
   "Authentication & credentials" block of **all ten** language
   partials (`prompts/partials/_language_*.md`), together with
   instructions to implement automatic re-authentication so the
   baked-in access renews itself. No prompt anywhere in the tree
   instructs env-based credential handling. Any description of
   this tool as env-credential-safe misdescribes its deliberate
   behaviour.
5. **"Captures can contain cookies/tokens; HARs sit in
   `~/.reverse-api/runs`" — CONFIRMED, and stronger than the
   review knew.** HARs are recorded at full fidelity with response
   bodies embedded (`browser.py:318-319,390-391`,
   `record_har_content="embed"`); there is no redaction,
   filtering, or scrubbing code anywhere in the tree. Tool results
   — which include whatever the agent read from a HAR — are
   persisted verbatim to the run's on-disk logs (truncated only at
   20,000 chars in `engineer.py:197`; untruncated in the JSONL
   message store, `messages.py:47-52`). No retention or deletion
   mechanism exists in the source.
6. **"Default configuration uses hosted model SDKs; config admits
   local models via Ollama/OpenCode." — CONFIRMED.** Defaults are
   hosted (claude / copilot `gpt-5` / cursor `composer-2.5` /
   codex account sign-in). The local route is real and detailed:
   `ollama_runtime.py` (loopback-only auto-start, models never
   auto-pulled) plus `opencode_engineer.py:165-185`, and the
   Hermes local-CLI backend.
7. **"Runs are resumable across sessions by run_id." — CONFIRMED
   with a correction.** The user-facing handle is the run_id
   (`history.json`, message logs keyed by run_id), but the actual
   resume is by the provider's session/agent id stored against the
   run (`cli.py` `_session_recorder`/`resume_run`; Codex
   `thread_resume`, Copilot `resume_session`, Cursor
   `resumeAgentId`, Hermes `--resume`, OpenCode `GET /session/{id}`).

## Findings the review could not have (it never read the source)

- **Permission bypass is the operating posture.** Auto mode runs
  the model with `permission_mode="bypassPermissions"`
  (`auto_engineer.py:236,253`); the shared permission callback
  auto-approves every tool except `AskUserQuestion`
  (`engineer.py:85-96`); Copilot uses
  `PermissionHandler.approve_all`; Codex runs
  `Sandbox.full_access` with `ApprovalMode.deny_all` ("nothing is
  then left to approve", `codex_engineer.py:302-323`); OpenCode
  permission replies are `"always"`, persisting approvals. The
  REPL suppresses the SDK's warning that `bypassPermissions`
  shadows `can_use_tool` (`repl/app.py:1447-1448`). For
  chrome-mcp, that unprompted agent controls the user's
  authenticated Chrome.
- **Anti-bot evasion is a core feature.** A ~125-line injected
  `STEALTH_JS` spoofs `navigator.webdriver`, plugins, WebGL
  vendor/renderer and more (`browser.py:40-166`), plus
  `playwright-stealth`; the Python-client prompt instructs
  preferring a TLS/HTTP2-fingerprint-cloaking library
  (`httpcloak`) to match browser fingerprints
  (`prompts/auto/system.md:10`, `_language_python.md:16-18`).
- **Auto-install and download-and-execute are routine.** The
  agent-browser runtime is installed globally on first use
  (`npm install -g agent-browser@0` — a major-version range,
  overridable by env/config — `agent_browser.py:80-87,233-243`),
  with an `npx -y` download-and-run fallback that even the
  `--help` probe can trigger; OpenCode is started from
  `npx -y opencode-ai@latest` (`opencode_runtime.py:29,282-296`);
  the Cursor bridge's npm dependencies are installed automatically
  (`cursor_engineer.py:61-102`, lockfile-hash stamp, no signature);
  `agent-browser install` downloads its own Chrome. Generation
  prompts instruct `npm install`, `go mod tidy`, Maven resolution,
  fetching cJSON source by `curl` with no integrity check
  (`_language_c.md:5-6`), and — for PHP — installing a missing
  extension with "whatever package manager is available (e.g.
  `apt-get install -y php-curl`)" (`_language_php.md:3`). The
  `run` command also pip-installs a generated client's
  `requirements.txt` and, under `--auto-install`, missing modules
  (the module name is carefully validated to a plain identifier
  first, `cli.py` `_extract_missing_module`).
- **Verification is honor-system.** `report_client_verified`
  records any call and verifies nothing itself
  (`verification_mcp.py:51-54`); backends watch for the call.
- **Credential coupling.** The Codex backend symlinks rae's
  `auth.json` to the user's live `~/.codex/auth.json` so token
  refreshes are shared (`codex_engineer.py:53-79`); several
  children inherit the full process environment.
- **Phone-home is limited to an update check:**
  `utils.check_for_updates()` GETs
  `https://pypi.org/pypi/reverse-api-engineer/json` (2 s timeout,
  version comparison only) on session start. No analytics or
  telemetry calls were found anywhere in the tree;
  chrome-devtools-mcp is explicitly launched with
  `--no-usage-statistics`.
- **Genuine controls the review didn't credit:** Claude sessions
  are isolated by default (no user setting sources,
  `strict_mcp_config`, `utils.build_sdk_settings`); run_id path
  components are validated against traversal with defence in
  depth (`utils._validate_path_component`); the dry-run's
  output-dir probe uses a unique filename and refuses to touch an
  existing file; Ollama models are never auto-pulled; the Hermes
  error text recommends a pipe-to-shell installer but does not
  execute it.
- **Not found anywhere in the 60 files:** `eval`/`exec` of remote
  content, base64-decode-and-run (the one base64 use is OSC 52
  clipboard encoding of user-selected text), obfuscation, or
  credential-harvesting code. The exposure is architectural —
  prompts to a provider, raw captures on disk, an unprompted
  agent — not a payload.

## Verdict

The precondition is **discharged**: the source is read in full.
The review's ADAPT verdict stands and is strengthened — the
capability gap is real (nothing in the fathom family turns a
capture into a typed client), the workflow shape is worth keeping,
and the upstream CLI itself is not adoptable as an project
dependency: it inverts its own stated credential rule, runs
unprompted agents against the user's authenticated browser by
default, treats evasion as a feature, and installs floating
third-party code as a side effect of ordinary runs. The project
adaptation (this skill) is built on those findings.
