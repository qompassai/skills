# project-scene-spec/1 — training arena
Node count stated by this spec: 6

- root: ArenaRoot (Node3D)
  - Floor (StaticBody3D) — collision shape: BoxShape3D 20x1x20
  - SpawnA (Marker3D) — position (-6, 1, 0)
  - SpawnB (Marker3D) — position (6, 1, 0)
  - Banner (Sprite3D) — texture: asset id `banner_training` (project-relative)
  - Bounds (Area3D) — layer 2, mask 1 (explicit decision)
