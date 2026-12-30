# Bunker — live census of record, 2026-12-19 (GQ-05 refresh)

Every load-bearing fact in SKILL.md traces to one of these
artefacts, read live on primo via read-only commands
(`primo-ssh`: ls, cat, rg, sha256sum, git log/status) in
the refresh act. No service was started and no bunker
binary was invoked — CLI surfaces come from the mirror
source, per the tranche caution about stdio-serving
binaries. The deployed-service paragraph in SKILL.md is
the one exception: it cites the 2026-12-18 hatch records
and is labelled as not re-verified live.

## Artefacts read

1. **primo `/opt/bunker/` tree** (ls -R)
   - `bin/`: bunker, bunker-mcp, bunker-proxy, bunkeradm,
     bunkerd, plus `bunker-mcp.bak-20261215-pre-name-convention`.
   - Backup dirs: `bin.bak-20261215-112641/` (all five),
     `bin.bak-20261218-header-cure/` (bunkeradm, bunkerd).
   - `specs/`: agent-card.json only (plus its
     `.bak-20261215-gunsmith` twin). **No server.json.**
   - `config/` empty; `tools/` empty.
   - File dates: bunker / bunker-mcp / bunker-proxy
     2026-12-15; bunkeradm / bunkerd 2026-12-18.

2. **primo `/opt/bunker/specs/agent-card.json`**
   - generatedFrom: gunsmith 0.7.0, date 2026-12-15,
     sourceCommit `370bbef`.
   - registryName `ai.qompass/bunker`; implementation
     rmcp; invocation `/opt/bunker/bin/bunker-mcp`,
     stdio, protocolEra 2026-07-28; version `0.1.0`.
   - tools (8): artifact_index, artifact_list,
     artifact_pin, artifact_prune, artifact_push,
     artifact_verify, cache_info, path_push.
   - Description carries the triple-sign shape and the
     artifact_verify rule (classical required, SPHINCS+
     verified whenever advertised).

3. **Installed binary hashes** (sha256sum, primo)
   - bunkerd `ee419267af3aa7c69e7c13f7bac5cf6b6536eb36591fc364afd26a7f5219351b`
   - bunkeradm `6fbc10ae078287234ce7b28a971afa546ddae7f9e66421b90ce0fa126817927a`
   - bunker-mcp `f82da217cddea2124bcb8184b244ff3bb3c052cb4f3b956ac37850b9196bfeb5`
   - bunker `216c6786e93b2b506d51c336e77840aa17668a019c8430809158cd4a4e8f6bac`
   - bunker-proxy `211a92d6882bad2e56bb3ee4db31d21af20f591066f216767becfec6d2bb2de1`
   - bunkerd/bunkeradm hashes match the 2026-12-18 deploy
     record's named builds of main `5710fbf`
     (hatch `~/workspace/bunker-deploy-update-20261218/RECORD.md` §4).

4. **primo mirror `~/.GH/Qompass/bunker`** (git log/status, cat, rg)
   - HEAD `5710fbf` "Merge branch
     pax/bunker-artifact-header-cure-20261218"; history:
     `674f286` header cure, `370bbef` bunker-mcp
     serverInfo name convention (2026-12-15), `b3b3b9a`
     "bunker-mcp: wire MCP Tasks (SEP-2663) —
     artifact_push+path_push task-eligible", `20c6998`
     scip recipe. Status: main behind origin/main by 1;
     untracked `.well-known/`, `target/`.
   - Workspace members common/server/client/proxy, each
     crate `version = "0.1.0"`.
   - `client/src/bin/bunker-mcp/tasks.rs`: TaskPolicy
     augments exactly `artifact_push` | `path_push`;
     EXT_ID `io.modelcontextprotocol/tasks`.
   - `proxy/src/main.rs`: clap args --listen / 
     --rate-limit-burst (200) / --rate-limit-rps (100) /
     --tls-cert / --tls-key / --upstream
     (127.0.0.1:8080), env twins `BUNKER_PROXY_*`,
     listen default `[::]:4430`.
   - `server/src/main.rs`: bunkerd --mode ValueEnum
     {Monolithic, ApiServer, GarbageCollector,
     DbMigrations, GarbageCollectorOnce, CheckConfig},
     --config/-f, --listen/-l, --tokio-console.
   - `server/src/bin/bunkeradm.rs`: 7 subcommands
     (GenerateHybridKey, MakeToken, ShowHybridPublicKey,
     GenerateSphincsKey, ShowSphincsPublicKey,
     MigrateCacheKeys, ArtifactRetention{--cache,
     --apply; dry-run default}).
   - `client/src/main.rs`: Command {Artifact{push, ls,
     pin, unpin, pull, rm}, Login, Use, Push, Cache,
     WatchStore, GetClosure(hidden)}.

5. **Hatch records cited (not live artefacts)**
   - `~/workspace/bunker-deploy-update-20261218/RECORD.md`
     §1 (service live since 2026-12-12 on the OCI box,
     bunker.qompass.ai, proxy :4430 Let's Encrypt,
     production cache `qompass`) and §4 (Dec-18
     redeployment + hashes).
   - Defect list of record: hatch
     `~/workspace/fleet-grill-evaluation-20261219/L12-slipway-wannier-signet-bunker.md`,
     bunker section.
