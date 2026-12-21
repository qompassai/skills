# Cell: Bulkhead

- **Name:** Bulkhead
- **Forces:** Work that shares one pool — one GPU, one host, one
  credential store — can starve or contaminate everything else in
  the pool. A runaway job is a local fault; a runaway job that takes
  the shared resource down with it is a collection fault.
- **Solution (project-authored):** Partition the pool so a fault is
  contained to its compartment: one heavy job at a time on the
  shared accelerator, separate stores and keys per side of the
  project's content line, separate seats for evaluation work.
- **Project instance:** The workstation's GPU discipline — heavy compute runs
  one job at a time so a single tenant cannot OOM the card for
  every other pass — and the  partition: mechanism crosses
  between the project's sides, content and credentials never do.
- **Counter-instance:** Two read-only lookups over a static file do
  not need compartments. Partitioning cheap, harmless, stateless
  work buys isolation nobody can spend.
- **Lead:** DovAmir/awesome-design-patterns, Cloud / Microservices
  sections. Lead only — see LICENCE-LEDGER.md.
