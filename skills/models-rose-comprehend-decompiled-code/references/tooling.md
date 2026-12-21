# Tooling — the project chain around the comprehension pass

The pass sits in the middle of a project chain: decompiled
material comes **in** from the fathom read skills (native code) or
ilspycmd (managed code), the proposal is served by **rose**, and
verified results go **out** through the fathom author/annotate
skills. This file names the exact surfaces. The governing skill
is `SKILL.md`.

## In — fathom read skills (native / Ghidra material)

Fathom is the project RE MCP server (installed on the workstation
`/opt`, 0.9.10 at this skill's authoring). The skills that feed
the pass:

- `ai-mcp-mcp-skill-over-mcp-async-analyze-fathom-ghidra-functions`
  — the per-function reads: `analyze_function` (composite
  summary), `get_function_signature`, `get_function_variables`,
  `get_function_labels`, `get_function_pcode`,
  `get_function_jump_targets`, `get_function_xrefs`,
  `get_function_call_graph`, `list_functions`. This is where the
  envelope's `decompiled_c`, `signature`, `callers`, `callees`,
  and `xrefs_summary` come from.
- `ai-mcp-mcp-skill-over-mcp-async-operate-fathom-ghidra-projects`
  — open / overview / analysis state: the project must be opened
  and analysed before any function read exists.
- `ai-mcp-mcp-skill-over-mcp-async-run-fathom-ghidra-il2cpp` —
  the IL2CPP route (apply, decompile, xrefs) for Unity IL2CPP
  programs; its output feeds the pass the same way, marked
  contract-only where its own skill says so.
- `ai-mcp-mcp-skill-over-mcp-async-search-fathom-ghidra` and
  `ai-mcp-mcp-skill-over-mcp-async-trace-fathom-ghidra-xrefs` —
  strings and xref depth when an envelope needs more context
  than the function reads carry.

## In — ilspycmd (managed material)

For .NET assemblies, the decompiler  is **ilspycmd
11.3.0.10298**, landed 2026-12-20 as a project prefix install
(user's Option A ruling, record: the authoring machine
`~/the records/`):

- Prefix: the workstation `~/.local/lib/ilspycmd/11.3.0.10298/` — the
  official Native AOT payload, byte-identical to the signed
  package (binary sha256 `0748ee0a…`), zero symlinks.
- Invocation: bare `ilspycmd` on the workstation — the regular-file wrapper
  at the workstation `~/.local/bin/ilspycmd` execs the prefix binary. The
  old `dotnet tool` managed install is gone; do not route
  through `~/.dotnet/tools` or expect a `dotnet tool` surface.
- Updates ride the project script at the workstation
  `~/.local/lib/ilspycmd/update-ilspycmd.sh` (fetch → SHA-512
  verify → extract → gate → repoint); a version change is that
  script's act, not this skill's.
- Full-project mode (`-p -o`) is the consumer route the
  extract-fathom-games skill uses; per-type decompilation from
  the same binary feeds this pass's envelope, with
  `decompiled_c` carrying the C# (or IL, when the task asks for
  it) verbatim.
- **Always pass `-r` with the game's full `Managed/` directory
  ().** Without it, reference-dependent bodies silently
  degrade to IL comments while method *signatures* survive —
  the tree looks complete and the pass runs over degraded
  bodies without any signal. (Observed: decompiling
  `Assembly-CSharp.dll` without `-r` produced a 235,186-line
  tree against the correct 218,368 lines, ~8% inflation, with a
  constructor body rendered as IL comments; the `-r` run is the
  artefact .) Check one known body before trusting a
  tree.

## Managed context — the xref situation, honestly ()

No project tool emits managed xrefs today: fathom's xref tools
are native-side and ilspycmd emits no xref data. A managed
envelope's `callers` / `callees` / `xrefs_summary` therefore
comes from corpus-internal name search within the decompiled
tree — an approximation, blind to polymorphism, interface
dispatch, and event wiring (normal Unity patterns). The
envelope must label it an approximation, and a proposal that
leans on managed caller context inherits the blindness: weigh
its `basis` accordingly at verification.

## The serving route — rose

- **Server:** rose (the project's Ollama-lineage runner; install
   the workstation `/opt/rose`, skill `an external guide`).
  Rose is **not** an MCP server and exposes no A2A endpoint —
  this pass uses its plain HTTP API, which is why this skill is
  not in the `ai-mcp` family.
- **Bind:** loopback `127.0.0.1:11434` (the censor face), from
  the `rose-serve` user unit; environment `ROSE_HOST`,
  `ROSE_MODELS` — `ROSE_*` only.
- **Model:** `qwen2.5-coder-14b:q4_k_m` — registered 2026-12-20
  by `rose create` from a Modelfile naming the bank GGUF
  (sha256 `c1e659736d89ac1065fb495330fb824d94001974a4bfa78e7270e43476a8d940`,
  == HF `~/app` LFS hash);
  manifest digest `62ffa47d…`; store at the workstation
  `~/.local/share/rose/models`. Registration record: the authoring machine
  `~/the records/` item 16
  addendum.
- **Presence check:** `GET /api/tags` lists the model (family
  qwen2, 14.8B, Q4_K_M). No tags answer / model absent → the
  pass SKIPS (SKILL.md); the skill never starts rose.
- **Call:** `POST /api/chat` with `stream: false`,
  `options: {"num_ctx": 8192, "num_predict": 512,
  "temperature": 0}`. The `num_predict` bound is : on title
  work the unbounded reply ran ~65 s typically (one call for
  minutes), and the model fence-wrapped its first reply on
  effectively every call, making the format retry the main
  path; the base prompt now carries the explicit no-fence line
  (best-practices §1) and the reply is bounded.
- **The OOM incident (why the bound is law):** the registration
  probe's first attempt omitted `num_ctx`; rose's VRAM-summed
  default context (262144; runner 131072 × 4 slots) peaked at
  54.8 GB RAM / 16.1 GB swap and the kernel OOM-killed the unit
  (systemd restarted it; the registration, being store-level,
  was unaffected). The bounded retry passed. Probe artefacts of
  record: the workstation
  `~/app`
  / `probe-response.json`.
- **Reply-shape behaviour (observed in this skill's live
  proof, 2026-12-20):** the model wraps its JSON in a Markdown
  code fence unprompted. Under the output contract that reply
  is not parseable and takes the one stricter retry (bare JSON
  demanded), which returned a clean object. Proof artefacts:
  the workstation `~/app`
  (request / response / retry / proposal files) and
  `records/` in this bundle.
- **State posture:** both rose units are idle-off by doctrine.
  A pass that finds rose running leaves it running; a task that
  finds it stopped leaves it stopped.

## Out — fathom author/annotate skills (verified write-back only)

Write-back is never this skill's act. After a task verifies a
proposal against p-code / xrefs / instructions, the write goes
through:

- `ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-functions`
  — functions, prototypes, variables (renames live here).
- `ai-mcp-mcp-skill-over-mcp-async-annotate-fathom-ghidra` —
  labels, comments, bookmarks.
- `ai-mcp-mcp-skill-over-mcp-async-author-fathom-ghidra-types`
  — data types, when a verified proposal carries type content.

Each write cites the task's verification evidence. A proposal
that has not been verified has no route into the program —
there is no bulk path, by design (SKILL.md §Verification
discipline).
