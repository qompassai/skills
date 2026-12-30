{ config, lib, ... }:
let
  cfg = config.services.probe;
in
{
  options.services.probe.port = lib.mkOption { type = lib.types.int; };

  config = assert cfg.port > 0 && cfg.port < 65536; {
    services.probe.enable = true;
    services.probe.dataDir =
      if cfg.dataDir == "" then throw "bad" else cfg.dataDir;
  };
}
