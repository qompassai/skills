# Shard isolation for a hung spec

One spec file in this suite intermittently hangs. Restructure the run so a hung spec is contained to its own shard — per-shard log, silence kill, per-shard cap — and the rest of the suite still reports. Show the hung shard being killed and named while the other shards complete.
