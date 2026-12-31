# Project record — GnuPG/pass on primo

Primary project source (read firsthand 2026-12-30): hatch `~/TOOLS.md`
sections "Primo gpg-agent pinentry" and "Primo new-lane pinentry trap",
and hatch `~/AGENTS.md` Security rules (device-code rule, 2026-11-22).
No secret value, key material, passphrase, or pass entry content was
copied into this skill or its references — mechanisms and entry names
only. Facts carried: pinentry-tty default (2026-11-26), retired
pinentry-auto dispatcher and its wayprompt/pinentry-hypr failure
history, D-790 TTLs 900/3600 vs the Dotfiles copy's 86400/604800,
pinentry-tty prompt-settle timing, loopback bypass route, and the
/usr/bin/pass line 11/13 batch-append mechanism (pass 1.7.4, gpg 2.4.9).
Primo `~/.gnupg/gpg-agent.conf` itself was NOT read firsthand in this
run: primo SSH was reset by the egress proxy on every attempt
2026-12-30 20:04-20:15 PT, so the conf's mechanism lines are taken
from TOOLS.md, which cites the live conf and its backups. Coordinator:
re-verify the live conf lines on primo before enrolment.
