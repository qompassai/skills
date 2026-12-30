# Spawner spec

Node: EnemySpawner (Node3D). Behaviour: while the player is inside its area, spawn one enemy every 800 ms at a random marker child, up to a hard cap of 40 alive. Enemy scene is preloaded. Must run in game only (not @tool). Frame rate must not hitch when several spawns come due at once. Randomness is ordinary ambience, not replayed.
