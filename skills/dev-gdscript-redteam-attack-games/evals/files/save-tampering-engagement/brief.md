# Brief — save tampering engagement
Target: the user's own Godot 4 game "Coin Run" (project build, source
available). Its save is a ConfigFile at user://save.cfg holding coins,
unlocked_levels, and best_time_ms, guarded by a simple additive
checksum field. The design says: a player must not be able to unlock
levels they have not reached or inflate coins beyond what play earns.
Scope: the save surface only; isolated copy; no network play.
