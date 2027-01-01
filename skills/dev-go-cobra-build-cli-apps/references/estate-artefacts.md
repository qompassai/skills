# Estate artefacts — verified on primo 2026-12-31

- primo `~/.GH/Qompass/rose/go.mod` — module `the rose Go module`, `go 1.27.0`, direct `the spf13 cobra package v1.7.0`; `github.com/the spf13 pflag package v1.0.5 // indirect` only; no viper anywhere in the file.
- primo `~/.GH/Qompass/rose/` (the cmd package) — Cobra imported across command files (cmd.go, cert.go, ops.go, fit_tune.go, launch/launch.go and more) with tests beside them (cmd_test.go, cmd_launcher_test.go, launch/command_test.go) using the SetArgs/SetOut test pattern.
- Partial coverage this skill closes: primo served `dev-go-fullstack-build-apps` teaches stdlib CLI dispatch only — no command tree, RunE discipline, validators, or completion generation.
