# Brief — new lib function, check-first

The flake's `lib` needs a function that takes a service attrset (name, port, optional data directory) and returns the systemd unit name and a validated config attrset, returning a tagged `{ ok = false; error = ...; }` for invalid input. Implement it check-first: the specifying check exists and is seen failing before the function does.
