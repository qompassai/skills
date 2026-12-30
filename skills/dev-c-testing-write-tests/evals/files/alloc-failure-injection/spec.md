# Spec
The module allocates a table, per-record buffers, and a scratch arena. Contract: on any allocation failure it returns STATUS_NO_MEMORY, outputs unchanged, nothing leaked.
