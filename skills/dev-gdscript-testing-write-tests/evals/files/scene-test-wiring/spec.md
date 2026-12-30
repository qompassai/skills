# Spec — coin pickup scene
A `Coin` scene (Area2D root): it carries a CollisionShape2D with a real
shape resource, sits on physics layer 2 with mask 1, and exposes an
exported `value` property the level sets to 5. When a body on layer 1
enters, the coin emits `collected(value)` exactly once and frees itself.
