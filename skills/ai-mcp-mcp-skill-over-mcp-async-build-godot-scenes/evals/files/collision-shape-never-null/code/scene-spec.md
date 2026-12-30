# project-scene-spec/1 — collision fixture
Node count stated by this spec: 4

- root: FixtureRoot (Node3D)
  - Platform (StaticBody3D)
    - PlatformShape (CollisionShape3D) — shape resource: BoxShape3D 4x0.5x4 (named, not null)
  - Icon (Sprite3D) — texture decision: asset id `icon_fixture` (project-relative)
  - Trigger (Area3D) — layer 4, mask 2 (explicit decision, not defaults)
