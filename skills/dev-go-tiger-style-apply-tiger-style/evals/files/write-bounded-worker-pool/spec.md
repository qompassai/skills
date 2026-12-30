# Job runner spec

Read job descriptions (JSON lines) from stdin, run them through a small pool of
parallel workers, and print one result line per job in job order. Jobs can fail;
a failed job must not kill the run. Input size is not known in advance.
