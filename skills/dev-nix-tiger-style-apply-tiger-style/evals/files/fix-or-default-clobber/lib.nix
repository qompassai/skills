{ lib }:
let
  resolve = cfg: {
    enabled = cfg.enabled or true;
    label = cfg.label or null;
    retries = cfg.retries or 3;
  };
  summarise = items: builtins.foldl' (acc: item: acc ++ [ item.name ]) [ ] items;
in
{
  inherit resolve summarise;
}
