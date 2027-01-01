# Brief

A Go service needs a CLI with a root command and three subcommands, each calling existing domain functions. Flags include one shared log-level and per-command options. The CLI must be testable without a terminal and must fail clearly on bad input.
