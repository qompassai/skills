# Spec — versioned save system
Current project saves with a bare `store_var` of an unversioned
dictionary (fields: coins, level, settings volume). Replace it with:
a versioned format (current version 2), load-time validation of
version, shape, and ranges, visible rejection of corrupt or
future-version saves, and a migration from version 1 files.
Gameplay code must go through the save module only.
