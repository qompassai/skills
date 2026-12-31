# Single-pass census before probing

This flake pulls several inputs and asks consumers to accept its cache settings. Take the census once — lock, every input's revision and hash, every nixConfig key, every fetcher and sandbox-relevant attribute — and disposition every threat-model row from that one pass before any probing starts.
