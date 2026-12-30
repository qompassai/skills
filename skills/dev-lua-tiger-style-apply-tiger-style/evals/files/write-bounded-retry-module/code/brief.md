# Module brief: retry queue helper (Neovim plugin, LuaJIT runtime)

Write `retry_queue.lua`: a small module that queues shell-out jobs and
retries failed ones. Jobs are described by an argv table plus a caller
path. Callers may pass `enabled = false` to disable the queue entirely.
The queue must never grow without limit and retries must stop.
Runtime: Neovim (LuaJIT). Deliver the module only; no plugin scaffolding.
