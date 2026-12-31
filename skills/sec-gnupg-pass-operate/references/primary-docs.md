# Primary documents

- GnuPG manual — gpg-agent, pinentry modes (loopback/error), cache
  TTL options (`default-cache-ttl`, `max-cache-ttl`):
  https://gnupg.org/documentation/manuals/gnupg/
- GnuPG agent configuration (`gpg-agent.conf`, `pinentry-program`,
  `gpgconf --check-options`): same manual, "Agent Options" /
  "Invoking gpg-agent".
- pinentry documentation (pinentry-tty behaviour, /dev/tty I/O):
  https://gnupg.org/documentation/manuals/pinentry/
- pass — the standard Unix password manager (GPG_OPTS construction
  is in the installed `/usr/bin/pass` script itself; read the local
  copy, lines 11 and 13, before citing the batch mechanism):
  https://www.passwordstore.org/
Verify version-specific claims against the installed primo copies;
the project record in project-record.md governs where they differ.
