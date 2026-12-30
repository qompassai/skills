# Brief — audit before accepting a flake's cache

A vendor flake the project wants to consume ships a `nixConfig` block suggesting an extra substituter and a trusted public key, and asks consumers to enable `accept-flake-config`. Audit the flake — its lock, inputs, fetchers, and build definitions — and report what accepting that config would actually trust, before anyone accepts it.
