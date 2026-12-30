# Live surface evidence — 2026-12-19 (GQ-05 refresh)

All facts read firsthand from primo via read-only probes
(`primo-ssh`: `cat`, `ls`, `sha256sum`, `git log`,
`systemctl --user is-active/is-enabled`, and
`/opt/rose/bin/rose --help` / `--version`). No service was
started.

## Binary

- `sha256sum /opt/rose/bin/rose` →
  `8b1815d2c08f1549b1860197185998cc2df3342ee01e94452d29aaed16f07dec`,
  41,190,560 bytes, dated 2026-12-15 20:54.
- Backups beside it: `rose.bak-20261214-prerefresh`,
  `rose.bak-20261215-xdg`, `rose.pre-b12977`.
- `rose --version` → "Warning: could not connect to a running
  Rose instance / Warning: client version is 0.0.0", exit 0.
- `rose version` → `Error: unknown command "version" for
  "rose"`, exit 1.
- `rose --help` available commands: serve, create, show, run,
  stop, pull, push, list, ps, cp, rm, cert, registry-key,
  identity-key, fit, tune, ops, launch, help. Help text for
  `registry-key`: "Provision the dedicated registry key
  (registry_ed25519 in the XDG config home)"; `identity-key`:
  "(id_ed25519 in the XDG config home)"; `cert`: "Provision
  TLS certificates for Rose's hybrid-TLS transport".

## /opt tree

- `/opt/rose/{bin,config,lib,specs,tools}`; `config/` and
  `tools/` empty; `lib/rose/` holds the ggml/llama libraries
  (incl. `cuda_v13/`).
- `/opt/rose/specs/` holds only `agent-card.json`
  (2026-12-12) and `agent-card.json.bak-20261212-a2a`.
  **No `server.json`.**

## Agent card (`/opt/rose/specs/agent-card.json`)

- name "Rose", version "0.0.0", provider Qompass AI.
- Description: "local model runner (an Ollama-lineage Go
  build)… Rose is not an MCP server and exposes no A2A
  endpoint"; CLI extension binding, invocation
  `/opt/rose/bin/rose`.
- Skills listed: model-serving, model-library,
  transport-and-identity.
- **Stale in the card:** its description says "the deployed
  rose-serve unit runs the mirror tree build, not this /opt
  binary", and its transport skill says keys are provisioned
  "under ~/.rose". Both are superseded — see the unit file
  and the binary's `--help` below. The card was not edited by
  this refresh (it is a primo artefact, outside the skill).

## Unit file (`~/.config/systemd/user/rose-serve.service`)

- `ExecStart=/opt/rose/bin/rose serve`
- `WorkingDirectory=/home/phaedrus/.GH/Qompass/rose`
- `Environment=ROSE_HOST=127.0.0.1:11434`
- `Environment=ROSE_MODELS=/home/phaedrus/.local/share/rose/models`
- `Environment=CUDA_VISIBLE_DEVICES=GPU-5752c826-3c0c-8ce4-f73c-1900dce3521d`
  (unit description: "Rose model server (loopback, rose
  store, A6000)")
- `systemctl --user is-active rose-serve` → inactive;
  `is-enabled` → disabled.

## Mirror tree (primo `~/.GH/Qompass/rose`)

- `git log` HEAD `1139e408` — "merge: land
  pax/rose-ple-route-20261208 — PLE split-table serving route
  (Gate 1 closed 2026-12-19)"; recent commits include
  `e4664811` "feat(xdg): resolve Rose homes XDG-first, retire
  ~/.rose on the serve path" and `a596c1f1` "Add the ops
  console".
- `docs/rose.md`: fork of Ollama at upstream tag v0.40.1;
  "Rose configuration uses `ROSE_*` variables only.
  `OLLAMA_*` variables are not aliases"; default store
  `$XDG_DATA_HOME/rose/models` (fallback
  `~/.local/share/rose/models`), `ROSE_MODELS` wins; default
  registry `harbor.qompass.ai`; "The HTTP API remains
  unauthenticated, as upstream's is; the default bind is
  loopback (`127.0.0.1:11434`)".
- Note: `docs/rose.md`'s "Not in this branch (yet)" still
  says the hybrid-TLS transport lives only on the old branch,
  while the live binary already exposes `cert` /
  `registry-key` / `identity-key`. That is a tree-docs defect
  (L16-products.md, rose tree docs item), not this skill's to
  fix.
