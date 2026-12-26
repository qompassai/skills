# Tools and gates of record

- Crate: `crates/lumen-factory` (lumen), module `src/groom.rs`.
- Types: `GroomSpec` / `LockSpec` (guide polyline in metres, strand
  count, curl turns + helix radius in mm, tint style id).
- Functions: `build_groom` (deterministic golden-angle expansion),
  `groom_digest` (SHA-256 build identity), `anchor_on_head`,
  `envelope_check` (Class A band, refusals by name).
- Landing gate: factory suite green under the project heavy broker;
  twin builds and a JSON freeze/thaw roundtrip digest-identical; sparse
  groom refused by the envelope.
