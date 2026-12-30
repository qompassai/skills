# Spec — test a NixOS module

The module runs a small HTTP service: it declares options for port and data directory, starts a systemd unit, and expects a runtime secret file to exist at activation. Test that the defaults are shaped correctly, that every declared system instantiates, and that the running system actually serves — including what must happen when the secret file is absent.
