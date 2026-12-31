# Documented basis

Primary sources:
- OpenSSH `ssh_config(5)` man page — `Include` glob order, first-obtained-value semantics, `IdentitiesOnly`, `ForwardAgent`, `ProxyJump`, `StrictHostKeyChecking`. https://man.openbsd.org/ssh_config
- OpenSSH `ssh(1)` man page — `-i`, `-J`, `-o`, `-T/-tt`, exit status 255. https://man.openbsd.org/ssh
- OpenSSH release notes (portable) — current client behaviour and deprecations. https://www.openssh.com/releasenotes.html

Project evidence (read firsthand on primo, 2026-12-30):
- Primo `~/.ssh/config` is 0 bytes; `~/.ssh/config.d/` holds `*.conf.enc` fragments plus the plaintext `90-project-aliases.conf`, whose own header states it is plaintext by design (host stanzas only), named 90- so it sorts last in the Include glob, and exists because without it a non-interactive ssh sees no aliases.
- The fragment's `github-ntranch` stanza: HostName github.com, User git, IdentityFile `~/.ssh/ntranch-primo`, IdentitiesOnly yes.
- Per-purpose public keys present on primo: `ntranch-primo.pub`, `aur_ed25519.pub`, `oci_qompass_ed25519.pub`, `id_ed25519_worklap.pub`, `phone_distcc.pub`, `ghost-vm-20261111.pub` (names only; no key material reproduced).
- Hatch `~/workspace/bin/primo-ssh`: forces `-F /home/hatch/.ssh/config`; its header explains the sandbox default lookup resolves primo to a dead address.
